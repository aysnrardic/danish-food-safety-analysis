# Behind the Smiley

### Danish Food Safety Inspection Analysis

Final Group Project — Introduction to Data Analytics  
ReDI School Denmark | December 2026

## Project Overview

In Denmark, food inspection results are publicly available through FindSmiley, a platform provided by the Danish Veterinary and Food Administration (Fødevarestyrelsen).

Our project explores food safety inspection outcomes across four supermarket chains that are part of everyday grocery shopping in Denmark:

- Netto
- REMA 1000
- Lidl
- 365discount

The aim is to understand overall inspection performance, consistency and what happens following a negative inspection result.

## Tools & Technologies

![Python](https://img.shields.io/badge/Python-2856A3?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2856A3?style=flat-square&logo=pandas&logoColor=white)
![Jupyter Notebook](https://img.shields.io/badge/Jupyter_Notebook-2856A3?style=flat-square&logo=jupyter&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-2856A3?style=flat-square)
![VS Code](https://img.shields.io/badge/VS_Code-4C5969?style=flat-square)

## Dataset

The original dataset contains information about food businesses, inspection dates and inspection results.

| Data Preparation Stage             | Records |
| ---------------------------------- | ------: |
| Original dataset                   |  58,907 |
| Grocery store records              |  11,792 |
| Selected supermarket chain records |   1,506 |

Each inspection unit contains up to four recorded inspection results.

For this analysis:

- Code 1 represents an inspection without remarks.
- Codes 2–4 are grouped as negative inspection results.

## Project Workflow

1. Data exploration and understanding
2. Data filtering and preparation
3. Data cleaning and standardisation
4. Data quality checks and validation
5. Exploratory data analysis
6. Data visualisation and interpretation
7. Data storytelling and final presentation

## Research Questions & Key Findings

### RQ1 — Overall Inspection Performance

**Which supermarket chain has the highest percentage of inspections without remarks?**

![Overall inspection results](visualizations/rq1_results.png)

Across all four supermarket chains, 4,705 out of 5,076 recorded inspections (92.7%) were without remarks.

| Supermarket | Inspections Without Remarks |
| ----------- | --------------------------: |
| REMA 1000   |                       94.2% |
| Netto       |                       92.9% |
| Lidl        |                       92.3% |
| 365discount |                       91.0% |

All four chains had more than 90% of recorded inspections without remarks.

### RQ2 — Consistency

**How common are repeated negative inspection results?**

![Repeated negative inspection results](visualizations/rq2_results.png)

This analysis includes only inspection units with all four results available. Repeated negative results are defined as two or more negative outcomes, which do not need to be consecutive.

| Supermarket | Repeated Negative Results |
| ----------- | ------------------------: |
| REMA 1000   |                      4.7% |
| Netto       |                      3.3% |
| 365discount |                      3.2% |
| Lidl        |                      2.2% |

Repeated negative results were uncommon across all four chains.

Interestingly, REMA 1000 had the highest percentage of inspections without remarks in RQ1, but also the highest percentage of repeated negative results in RQ2.

These findings highlight the importance of examining performance from different perspectives.

### RQ3 — What Happens Next?

**What happens at the next recorded inspection after a negative result?**

![Inspection outcomes following a negative result](visualizations/rq3_results.png)

| Next Inspection Outcome | Comparisons | Percentage |
| ----------------------- | ----------: | ---------: |
| Without remarks         |         327 |      91.9% |
| Negative again          |          29 |       8.1% |
| Total                   |         356 |       100% |

Most negative inspection results were followed by an inspection without remarks.

This describes an observed pattern and does not establish a causal relationship.

## Conclusion

The analysis shows generally positive inspection outcomes across the four selected supermarket chains.

Repeated negative results were uncommon, and most negative inspections were followed by a result without remarks.

Looking at overall performance, consistency and subsequent inspection outcomes together provides a more complete understanding than relying on a single percentage.

## Limitations

- The analysis covers only four selected supermarket chains.
- Each inspection unit contains up to four recorded inspection results.
- Inspection histories do not necessarily cover the same time period.
- Supermarket chains have different numbers of records and available inspection results.
- Inspection units do not necessarily represent unique physical stores.
- Inspection frequency and areas inspected may differ.
- The findings are descriptive and do not establish which supermarket chain is safest.

## Repository Structure

    danish-food-safety-analysis/
    ├── data/
    ├── notebooks/
    │   └── food_safety_analysis.ipynb
    ├── src/
    │   └── food_safety_analysis.py
    ├── visualizations/
    │   ├── rq1_results.png
    │   ├── rq2_results.png
    │   └── rq3_results.png
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## How to Run the Analysis

Install the required Python libraries:

    python -m pip install -r requirements.txt

Download the original dataset from FindSmiley and place the Excel file in the data folder as Smileydata.xlsx.

### Option 1 — Jupyter Notebook

Open the [Food Safety Analysis Notebook](notebooks/food_safety_analysis.ipynb) and run all cells in order.

### Option 2 — Python Script

Run the [Python analysis script](src/food_safety_analysis.py) directly from the project root:

    python src/food_safety_analysis.py

Both versions perform the same analysis and generate the three research question visualisations.

The generated charts are saved in the visualizations folder.

A newer dataset may produce different results because the source data is regularly updated.

## Data Source

Danish Veterinary and Food Administration (Fødevarestyrelsen)

[FindSmiley — Official Website](https://www.findsmiley.dk/)

## Project Context & Acknowledgements

This project was completed as part of the Introduction to Data Analytics course at ReDI School Denmark.

The project was presented during the final group project presentation session on 15 December 2026.

All analysis and findings are intended for educational purposes.
