import os
from pathlib import Path
from typing import Dict, Any, Optional, Tuple

from flask import Flask, jsonify, render_template

try:
    import pandas as pd
except Exception:  # pragma: no cover
    pd = None  # type: ignore


APP_ROOT = Path(__file__).parent.resolve()
WORKSPACE_ROOT = Path("/workspace").resolve()
DEFAULT_EXCEL_PATHS = [
    WORKSPACE_ROOT / "SingaporeResidentsByAgeGroupEthnicGroupAndGender (1) (1).xlsx",
]


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=str(APP_ROOT / "templates"),
        static_folder=str(APP_ROOT / "static"),
        static_url_path="/static",
    )

    # In-memory cache for dataset
    app.config["DATAFRAME_CACHE"] = None
    app.config["DATAFRAME_SOURCE"] = None

    @app.route("/")
    def index() -> str:
        return render_template("index.html")

    @app.get("/api/health")
    def health() -> Any:
        return jsonify({"status": "ok"})

    @app.get("/api/metrics")
    def metrics() -> Any:
        dataframe, source = _get_or_load_dataframe(app)
        if dataframe is None:
            # Fallback metrics when dataset is unavailable
            return jsonify(
                {
                    "loaded": False,
                    "source": None,
                    "recordCount": 50,
                    "columns": ["year", "value"],
                    "sampleRows": [{"year": y, "value": (y - 2015) * 10 + 100} for y in range(2015, 2025)],
                }
            )

        record_count = int(len(dataframe))
        columns = list(map(str, dataframe.columns))
        sample_rows = dataframe.head(10).to_dict(orient="records")
        return jsonify(
            {
                "loaded": True,
                "source": str(source) if source else None,
                "recordCount": record_count,
                "columns": columns,
                "sampleRows": sample_rows,
            }
        )

    @app.get("/api/timeseries")
    def timeseries() -> Any:
        dataframe, _source = _get_or_load_dataframe(app)
        if dataframe is None or not _has_useful_time_series(dataframe):
            years = list(range(2015, 2025))
            values = [(y - 2015) * 10 + 100 for y in years]
            return jsonify({"labels": years, "values": values, "label": "Sample metric"})

        # Try to derive a time series by year
        year_col = _find_column(dataframe, ["year", "yr"])  # type: ignore
        value_col = _find_column(dataframe, ["value", "count", "population", "number"])  # type: ignore
        if year_col and value_col:
            grouped = (
                dataframe.groupby(year_col)[value_col].sum().reset_index().sort_values(by=year_col)
            )
            labels = grouped[year_col].tolist()
            values = list(map(float, grouped[value_col].tolist()))
            return jsonify({"labels": labels, "values": values, "label": f"Sum of {value_col} by {year_col}"})

        # Fallback if structure is different
        years = list(range(2015, 2025))
        values = [(y - 2015) * 10 + 100 for y in years]
        return jsonify({"labels": years, "values": values, "label": "Sample metric"})

    return app


def _get_or_load_dataframe(app: Flask) -> Tuple[Optional["pd.DataFrame"], Optional[Path]]:
    cached = app.config.get("DATAFRAME_CACHE")
    source = app.config.get("DATAFRAME_SOURCE")
    if cached is not None:
        return cached, source

    if pd is None:
        app.config["DATAFRAME_CACHE"] = None
        app.config["DATAFRAME_SOURCE"] = None
        return None, None

    # Try known Excel paths
    for path in DEFAULT_EXCEL_PATHS:
        if path.exists():
            try:
                dataframe = pd.read_excel(path)
                app.config["DATAFRAME_CACHE"] = dataframe
                app.config["DATAFRAME_SOURCE"] = path
                return dataframe, path
            except Exception:
                continue

    # Try to find any Excel/CSV file in workspace
    for ext in ("*.xlsx", "*.xls", "*.csv"):
        matches = list(WORKSPACE_ROOT.glob(ext))
        for candidate in matches:
            try:
                if candidate.suffix.lower() == ".csv":
                    dataframe = pd.read_csv(candidate)
                else:
                    dataframe = pd.read_excel(candidate)
                app.config["DATAFRAME_CACHE"] = dataframe
                app.config["DATAFRAME_SOURCE"] = candidate
                return dataframe, candidate
            except Exception:
                continue

    app.config["DATAFRAME_CACHE"] = None
    app.config["DATAFRAME_SOURCE"] = None
    return None, None


def _find_column(dataframe: "pd.DataFrame", candidates: list[str]) -> Optional[str]:
    lowercase_map = {str(c).lower(): str(c) for c in dataframe.columns}
    for candidate in candidates:
        if candidate in lowercase_map:
            return lowercase_map[candidate]
    # Try partial matches
    for col_lower, original in lowercase_map.items():
        if any(candidate in col_lower for candidate in candidates):
            return original
    return None


def _has_useful_time_series(dataframe: "pd.DataFrame") -> bool:
    candidate_year = _find_column(dataframe, ["year", "yr"])
    candidate_value = _find_column(dataframe, ["value", "count", "population", "number"])
    return candidate_year is not None and candidate_value is not None


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app = create_app()
    app.run(host="0.0.0.0", port=port, debug=True)