# Statistical Analysis of Singapore Demographics

A Jupyter Notebook project that performs comprehensive data cleaning, transformation, and exploratory statistical analysis on Singapore demographic data by age group, gender, and ethnicity (1957–2023).

## Project Structure

* **`Statistical Ananlysis of Singapore Demographics (1).ipynb`**
  Main notebook containing all code for data ingestion, cleaning, EDA, and visualization.
* **`SingaporeResidentsByAgeGroupEthnicGroupAndGender (1).xlsx`**
  Source Excel file with multiple sheets:

  * Total Residents, Total Female Residents, Total Male Residents
  * Total Malays (Male/Female), Total Chinese (Male/Female), Total Indians (Male/Female)
  * OEGT, OETM, OETF (Other ethnic groups)
* **`for_ethnicity_cleaned_1.csv`**
  Exported CSV of cleaned, long-format population data by year, gender, and ethnicity.

## Requirements

* Python 3.8+
* Jupyter Notebook
* Pandas
* NumPy
* Matplotlib
* Seaborn
* OpenPyXL (for `.xlsx` support)

## Installation

```bash
git clone https://github.com/Praj460/Statistical-Analysis-of-Singapore-Demographics.git
cd Statistical-Analysis-of-Singapore-Demographics
python -m venv venv
source venv/bin/activate       # On Windows use `venv\Scripts\activate`
pip install pandas numpy matplotlib seaborn openpyxl
```

## Usage

1. **Launch Jupyter Notebook**

   ```bash
   jupyter notebook
   ```
2. Open **`Statistical Ananlysis of Singapore Demographics (1).ipynb`** in your browser.
3. Run all cells in sequence to:

   * Load and parse each sheet from the Excel dataset.
   * Clean and reshape data into tidy, long format.
   * Apply gender and ethnicity labels.
   * Concatenate and export cleaned datasets.
   * Perform exploratory data analysis with descriptive statistics and visualizations.

## Notebook Overview

1. **Data Loading**
   Reads multiple sheets into Pandas DataFrames based on age, gender, and ethnicity.
2. **Data Cleaning & Transformation**

   * Filters out aggregated age brackets (e.g., ‘65 Years & Over’).
   * Handles missing values and renames columns.
   * Uses `pd.melt` to reshape data to long format.
3. **Labeling & Aggregation**

   * Adds `Gender` and `Ethnicity` columns.
   * Creates both detailed and total population DataFrames.
   * Exports cleaned data as CSV.
4. **Exploratory Statistical Analysis**

   * Descriptive statistics (mean, median, variance) for population distributions.
   * Time series plots to reveal demographic trends over decades.
   * Correlation heatmaps, histograms, and box plots to examine variability across groups.
5. **Insights & Conclusions**
   Summarizes key findings such as growth patterns, age distribution shifts, and ethnic composition changes over time.

## Customization

* **Additional Analyses**: Extend the notebook with advanced inferential statistics (e.g., hypothesis testing, regression modeling).
* **Data Sources**: Swap in other demographic datasets or update the Excel file for more recent years.
* **Visualization Styles**: Modify plots with Seaborn styles or Matplotlib customization.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

*Developed by Prajwal Anand*
