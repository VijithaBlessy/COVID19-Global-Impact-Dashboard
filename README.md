# COVID-19 Global Impact Dashboard

## Project Overview
This project analyzes global COVID-19 data to understand the impact of the pandemic across countries and over time. It uses Python for data cleaning, analysis, and visualization.

## Objectives
- Analyze COVID-19 cases and deaths across countries.
- Study daily and monthly trends.
- Explore vaccination progress.
- Compare case fatality rates and deaths per million.
- Present findings through clear visualizations.

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- Seaborn
- Plotly
- Jupyter Notebook

## Dataset
Source: Our World in Data – COVID-19 dataset.
The analysis uses selected columns for cases, deaths, vaccination, population, and dates.

### Dataset Download

The original COVID-19 dataset is available from Our World in Data.

**Dataset Source:** https://github.com/owid/covid-19-data/tree/master/public/data

Download the `owid-covid-data.csv` file and place it inside the `data/` folder.

The raw and cleaned CSV files are excluded from this GitHub repository because they exceed GitHub's standard file size limit.

### How to Run the Project

1. Clone this repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Download the dataset and place it in the `data/` folder.
4. Open `notebooks/COVID19_Analysis.ipynb` in Jupyter Notebook.
5. Run the notebook cells.

## Key Analysis
- Daily COVID-19 cases and deaths trends.
- Monthly cases and deaths comparison.
- Country-wise cases and deaths.
- Vaccination progress.
- Case fatality rate.
- Deaths per million population.
- Interactive global COVID-19 map.
## Project Visualizations

### COVID-19 Cases vs Deaths
![COVID Cases vs Deaths](visualizations/covid_cases_vs_deaths.png)

### Daily COVID-19 Cases Trend
![Daily Cases Trend](visualizations/covid_daily_cases_trend.png)

### Daily COVID-19 Deaths Trend
![Daily Deaths Trend](visualizations/covid_daily_deaths_trend.png)

### Monthly COVID-19 Cases Heatmap
![Monthly Cases Heatmap](visualizations/monthly_covid_cases_heatmap.png)

### Vaccination Progress
![Vaccination Rollout](visualizations/vaccination_rollout_trend.png)

### Top 10 Countries by Vaccination
![Top Vaccination Countries](visualizations/top_10_vaccination_countries.png)

### Interactive Global COVID-19 Map
[Open Interactive Global COVID-19 Map](visualizations/global_covid_cases_map.html)

## Project Structure
```text
COVID19_Global_Impact_Dashboard/
├── data/
│   ├── covid_data.csv
│   ├── covid_data_cleaned.csv
│   └── country_covid_summary.csv
├── notebooks/
│   └── COVID19_Analysis.ipynb
├── README.md
└── visualizations/
```

## Data Cleaning
- Selected relevant columns.
- Converted date values to datetime.
- Sorted records by country and date.
- Handled missing values.
- Created rolling averages and calculated indicators.

**Data note:** Missing daily case and death counts were filled with zero, while cumulative values were forward-filled within each country. Missing values may not represent actual zero counts.

## Disclaimer
COVID-19 figures are based on reported data and may vary due to differences in reporting and data availability. Calculated indicators should be interpreted with these limitations in mind.

## Conclusion

This project explores the global impact of COVID-19 using Python-based data analysis and visualization techniques.

It highlights country-wise cases and deaths, vaccination progress, monthly trends, and differences in reported impact across countries.

The interactive visualizations make the findings easier to explore and understand.

## Learning Outcomes

- Data cleaning and preprocessing using Pandas.
- Exploratory Data Analysis (EDA).
- Handling missing values.
- Creating visualizations using Matplotlib and Seaborn.
- Building interactive maps using Plotly.
- Git and GitHub version control.

## Future Enhancements

- Develop an interactive Power BI dashboard.
- Add country-wise filters and date range selection.
- Improve the analysis with additional public health indicators.

## Author
Vijitha Blessy V
