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



### Daily COVID-19 Cases Trend



### Daily COVID-19 Deaths Trend



### Monthly COVID-19 Cases Heatmap



### Vaccination Progress



### Top 10 Countries by Vaccination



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

## Author
Vijitha Blessy V