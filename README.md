# Saudi Sector Scorecard (2022-2025)

Which Saudi sector performs best? This project compares 16 listed companies in 6 sectors on revenue growth, net margin, profit stability and stock return.

**[Open the live dashboard](https://reyoof-ahmed.github.io/saudi-sector-scorecard/)** | **[See every step on one page](https://reyoof-ahmed.github.io/saudi-sector-scorecard/steps.html)**

![Dashboard](images/dashboard.png)

## Key findings

| Sector | Revenue growth | Net margin 2025 | Profit swing | Stock return | Average rank |
|---|---:|---:|---:|---:|---:|
| Banking | 36.7% | **60.1%** | 41.8% | 23.0% | **2.8** |
| Insurance | 69.6% | 5.5% | 61.5% | **67.0%** | 3.0 |
| Telecom | 17.6% | 17.4% | 71.4% | 51.0% | 3.2 |
| Retail | 19.7% | 6.0% | **34.0%** | -13.6% | 3.8 |
| Tourism & Entertainment | **99.1%** | 5.5% | 107.3% | 29.5% | 3.8 |
| Food | 4.5% | 7.4% | 178.5% | 31.4% | 4.5 |

Profit swing is the gap between the best and worst year, as a share of average profit. Average rank covers the four measures, and lower is better.

1. **No sector leads on everything.** Tourism & Entertainment grew fastest, but Banking kept the largest share of its revenue as profit.
2. **Banking is the most balanced sector, by a small margin** over Insurance and Telecom.
3. **Steady profit did not mean a good return.** Retail had the most stable profit and the only negative average stock return.
4. **Revenue growth explains little of the stock return.** It accounts for about 17% of the differences between the 16 companies.
5. **Sector says more about margin than size does.** A model using sector and revenue reached an R² of 0.63 on companies it had not seen. Revenue alone had no predictive value.

## Project steps

Open the files in this order to follow the work. The notebooks show the code with its results.

| | Step | What it covers | File |
|---:|---|---|---|
| 1 | **Collect the data** | Yahoo Finance and World Bank APIs, and web scraping from Wikipedia | [01_data_collection.ipynb](notebooks/01_data_collection.ipynb) |
| 2 | **Clean the data** | Missing values, duplicates, outliers, normalization and binning | [02_data_cleaning.ipynb](notebooks/02_data_cleaning.ipynb) |
| 3 | **Query with SQL** | A SQLite database, with one query for each of questions 1 to 4 | [03_sql_analysis.ipynb](notebooks/03_sql_analysis.ipynb) |
| 4 | **Analyze in Excel** | Formulas, pivot tables with slicers and a dashboard sheet | [excel_analysis.xlsx](excel/excel_analysis.xlsx) |
| 5 | **Visualize** | Charts, a map, the regression for question 5 and the scorecard | [04_charts_and_model.ipynb](notebooks/04_charts_and_model.ipynb) |
| 6 | **Predict net margin** | Three scikit-learn models and a test on unseen companies | [05_model.ipynb](notebooks/05_model.ipynb) |
| 7 | **Build a web dashboard** | Dash app with sector and year filters, plus a [web version](https://reyoof-ahmed.github.io/saudi-sector-scorecard/) | [app.py](app.py) |
| 8 | **Build a Power BI report** | Two pages: overview and scorecard | [Saudi_Sector_Scorecard.pbix](powerbi/Saudi_Sector_Scorecard.pbix) |
| 9 | **Present the findings** | Results, what I noticed and limits in 11 slides | [Saudi_Sector_Scorecard.pptx](presentation/Saudi_Sector_Scorecard.pptx) |

The daily share price files are not included because they are Yahoo Finance data. Notebook 03 needs them in `data/<sector>/<company>.xlsx` to run again. [This page](https://reyoof-ahmed.github.io/saudi-sector-scorecard/steps.html) shows every step with its code and results.

## Questions

1. Which sector grew its revenue the most?
2. Which sector keeps the most profit from each riyal of revenue?
3. Which sector has the most stable profits?
4. Which sector gave investors the highest return?
5. Do companies that grow faster also have higher stock returns?

## Companies

| Sector | Companies |
|---|---|
| Banking | AlRajhi, Alinma, Albilad |
| Food | Almarai, Savola, Sadafco |
| Insurance | Bupa, Tawuniya |
| Retail | Jarir, Extra, Othaim |
| Telecom | STC, Mobily, Zain |
| Tourism & Entertainment | Seera, Leejam |

## Tools

Python (pandas, Matplotlib, Seaborn, Folium, scikit-learn), SQL (SQLite), Excel, Power BI, Plotly, Dash and PowerPoint

## Run the dashboard

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:8050.

## Power BI report

![Power BI overview](images/powerbi_overview.png)

![Power BI scorecard](images/powerbi_scorecard.png)

## Limitations

- The 16 companies are a selection and do not represent whole sectors. Four years is a short period.
- Profits in 2024 include large one-off gains: Savola's Almarai stake and STC's sale of its controlling stake in TAWAL. They raise the profit swing for Food and Telecom.
- Bank revenue is operating income, so bank margins are not fully comparable with other sectors.
- Sadafco's year ends in March for 2022 and 2023, and in December for 2024 and 2025.
- Stock return covers price change and cash dividends. It may not include the Almarai shares that Savola distributed to its shareholders.
- This is a learning project, not investment advice.
