# COVID-19 Global Impact Dashboard

An interactive data analytics project exploring global COVID-19 cases, deaths, and vaccination trends across countries from 2020 to 2026.

🌐 **Live Dashboard:** https://vijithablessy.github.io/COVID19-Global-Impact-Dashboard/

## Project Overview

This project analyzes global COVID-19 data to understand the pandemic's impact across countries and over time. It involves data cleaning, preprocessing, exploratory data analysis (EDA), visualization, and an interactive web dashboard.

Users can explore country-wise statistics, select date ranges, compare metrics, and visualize geographical trends through an interactive world map.

## Objectives

- Analyze reported COVID-19 cases and deaths across countries.
- Explore daily and monthly pandemic trends.
- Study vaccination progress.
- Compare case fatality rates and deaths per million.
- Build an interactive dashboard for data exploration.
- Present meaningful insights through visualizations.

## Tools & Technologies

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Dashboard:** HTML, CSS, JavaScript, Plotly.js
- **Development:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub
- **Deployment:** GitHub Pages and GitHub Actions
- **BI Tool:** Power BI

## Dataset

**Source:** Our World in Data – COVID-19 Dataset

Dataset: https://github.com/owid/covid-19-data/tree/master/public/data

The project uses COVID-19 records containing country, date, cases, deaths, vaccination, and population information.

The original and cleaned datasets are excluded from the repository because of their large file sizes. An optimized monthly summary dataset is included for the live dashboard.

## Data Cleaning & Preprocessing

- Selected relevant columns for analysis.
- Converted date values into datetime format.
- Sorted records by country and date.
- Handled missing values.
- Forward-filled cumulative values within countries.
- Created seven-day rolling averages.
- Calculated case fatality rate and deaths per million.
- Generated monthly country-wise summary data for dashboard performance.

**Data assumptions:** Missing daily case and death counts were filled with zero during preprocessing. Cumulative values were forward-filled within each country. Missing reports may not represent actual zero cases or deaths.

## Interactive Dashboard Features

The deployed dashboard includes:

- Country selection dropdown.
- Country search functionality.
- Start month and end month filters.
- COVID-19 metric selection.
- Dynamic KPI cards.
- Monthly trend visualization.
- Top 10 countries comparison.
- Vaccination progress chart.
- Cases versus deaths comparison.
- Interactive COVID-19 world map.

All dashboard visualizations respond to the selected filters.

## Key Insights

1. The United States recorded the highest reported cumulative COVID-19 cases in the analyzed country/entity summary.
2. The United States also recorded the highest reported cumulative deaths in that summary.
3. Peru recorded a particularly high reported deaths-per-million figure.
4. Yemen recorded a particularly high reported case fatality rate.
5. Vaccination progress and reported death trends vary across countries; these comparisons alone do not establish causation.

These findings should be interpreted with reporting differences, missing data, and country/entity aggregation limitations in mind.

## Project Structure

```text
COVID19-Global-Impact-Dashboard/
│
├── data/
├── docs/
│   ├── index.html
│   ├── data/
│   │   ├── country_covid_summary.csv
│   │   └── covid_monthly_summary.csv
│   └── visualizations/
│
├── notebooks/
│   └── COVID19_Analysis.ipynb
│
├── visualizations/
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── COVID19_Global_Impact_Dashboard.pbix
├── COVID19_Global_Impact_Executive_Summary.pdf
├── prepare_dashboard_data.py
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Clone this repository:

   ```bash
   git clone https://github.com/VijithaBlessy/COVID19-Global-Impact-Dashboard.git
   ```

2. Open the project folder:

   ```bash
   cd COVID19-Global-Impact-Dashboard
   ```

3. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Place the source dataset in the `data/` folder if you want to reproduce the analysis.

5. Open `notebooks/COVID19_Analysis.ipynb` in Jupyter Notebook.

6. To run the dashboard locally:

   ```bash
   python -m http.server 8000 --directory docs
   ```

7. Open http://localhost:8000 in your browser.

## Project Deliverables

- Python data analysis notebook.
- Cleaned and summarized COVID-19 data.
- Power BI dashboard file.
- Interactive web dashboard.
- Executive Summary PDF.
- Public GitHub repository.
- GitHub Pages deployment.

## Deployment

The dashboard is hosted using GitHub Pages. GitHub Actions automatically deploys the website when changes are pushed to the `main` branch.

**Live Website:** https://vijithablessy.github.io/COVID19-Global-Impact-Dashboard/

## Disclaimer

This project is intended for educational and analytical purposes. COVID-19 statistics are based on reported data and may differ due to variations in reporting practices, data availability, and definitions. Country/entity totals may include regional aggregates and should not be treated as unique global totals.

## Learning Outcomes

- Data cleaning and preprocessing using Pandas.
- Exploratory Data Analysis.
- Missing-value handling.
- Statistical analysis and calculated indicators.
- Data visualization and interactive dashboard development.
- GitHub version control and project deployment.

## Author

**Vijitha Blessy V**

GitHub: https://github.com/VijithaBlessy

---

*Developed as part of a Data Analytics project.*