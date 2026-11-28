# Where should a development bank invest in urban transport? Congestion vs. economic productivity in Latin American cities

**Merged 1 million traffic records with city-level economic data and found no clear link between congestion and GDP per capita. Congestion tracks city size instead. Bogotá and Lima stand out as investment candidates: high congestion with lower or mid-range GDP per capita.**

[Congestion vs GDP per capita](images/readme\_congestion\_vs\_gdp.png)

**Tools:** Python (pandas, NumPy) · Jupyter Notebook · seaborn / matplotlib  
**Skills:** data cleaning and standardization · merging multiple sources · aggregation · exploratory data analysis · executive summary

---

## 1\. Business problem

A development bank wants to know **in which cities to invest in transport infrastructure** to raise productivity and well-being. The analysis answers three questions:

* Which cities combine high congestion with low economic productivity?
* Which cities show the best combination of efficient mobility and a strong economy?
* Which variables seem most related to urban development?

## 2\. Data

* **TomTom Traffic Index:** 1,004,464 real-time traffic records (congestion index, jam delay, travel time per 10 km) for cities worldwide.
* **OECD Cities:** 30 rows of yearly GDP per capita, unemployment, PM2.5 and population for Latin American cities.
* Both datasets were provided by TripleTen for educational purposes. The raw files are not included. The clean, merged output is in [`data/ladb\_mobility\_economy\_2024\_clean.csv`](data/ladb_mobility_economy_2024_clean.csv).

## 3\. Approach

1. **Cleaning:** renamed columns to `snake\_case` and converted dates to `datetime`. Text numbers in European format (`15.782,00`, `6.2%`) became floats.
2. **Filter to 2024:** extracted the year from timestamps and kept only 2024 records.
3. **Aggregation:** averaged traffic metrics per city, which turns about 1M rows into one row per city.
4. **Merge:** inner join on `city` + `year` between traffic and economy, which leaves **15 cities in 7 Latin American countries**.
5. **Exploration:** boxplot of congestion, GDP per capita distribution, and city-by-city comparisons of congestion vs. GDP and congestion vs. population.

## 4\. Key findings

1. **Mexico City is the most congested city in the whole TomTom dataset for 2024**, with an average jam delay of 2,833 minutes, ahead of Tokyo (2,153) and New York (2,133).
2. **No clear relationship between congestion and GDP per capita.** Montevideo has the highest GDP per capita in the sample ($26,176) and the lowest congestion (50 min). Mexico City has both high GDP ($21,111) and the highest congestion.
3. **Congestion follows population.** The largest cities (Mexico City, São Paulo, Bogotá, Lima) are the most congested. **Buenos Aires and Rio de Janeiro are exceptions**: they are large but only moderately congested, which is worth studying as possible good practices.
4. **Bogotá (1,142 min, $11,442) and Lima (1,052 min, $13,472)** combine high congestion with lower or mid-range GDP per capita. The sample median is $12,381.

[Congestion vs population by city](images/congestion\_vs\_population\_by\_city.png)

## 5\. Recommendations

* **Prioritize Bogotá and Lima** for transport infrastructure investment. They have the most severe congestion relative to their economic capacity to solve it on their own.
* **Mexico City** has the largest problem in absolute terms, but it also has one of the highest GDPs per capita in the sample. Co-financing could work better there than full funding.
* **Study Buenos Aires and Rio de Janeiro** to understand what keeps congestion moderate despite their size.
* **Validate the sources before deciding.** Santiago's GDP per capita ($2,277) looks inconsistent with the rest of the sample and should be checked. The analysis also covers only one year (2024).

## 6\. Repository structure

```
├── data/
│   └── ladb\_mobility\_economy\_2024\_clean.csv   # final merged dataset (15 cities, 2024)
├── images/                                    # charts used in this README
├── notebooks/
│   └── urban\_mobility\_economy.ipynb           # full analysis (in Spanish)
├── src/
│   └── readme\_charts.py                       # builds the summary chart above
├── requirements.txt
└── README.md
```

## 7\. How to run

```bash
pip install -r requirements.txt
python src/readme\_charts.py   # rebuilds the summary chart from the clean dataset
```

The notebook reads the raw TomTom and OECD files from the TripleTen platform (`/datasets/...`). To rerun it end to end, download those files and update the paths in the first cells.

---

**Resumen (ES):** Unión de 1 millón de registros de tráfico (TomTom) con indicadores económicos de la OECD para 15 ciudades latinoamericanas (2024). No hay una relación clara entre congestión y PIB per cápita: la congestión sigue más bien al tamaño de la ciudad. Bogotá y Lima son las candidatas prioritarias para invertir en transporte, porque combinan alta congestión con un PIB per cápita bajo o medio.

**Author:** Laura Ordoñez Mora, Business \& Data Analyst · [LinkedIn](https://www.linkedin.com/in/lauraordonezmora)  
*Project completed as part of the TripleTen Data Analyst Bootcamp.*

