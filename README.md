# The GLP-1 Boom: Ozempic, Wegovy and Mounjaro in England

Business analytics capstone project (Ironhack Data Analytics Bootcamp) analysing the growth and cost of GLP-1 drugs in NHS primary care in England, using real, open NHS prescribing data, plus the clinical trials pipeline of new GLP-1 drugs.

- **Live dashboard (Streamlit):** https://glp1-boom.streamlit.app
- **Presentation:** https://sites.google.com/view/glp1-boom/full-page-embed

---

## Business problem

GLP-1 drugs such as Ozempic, Wegovy (semaglutide) and Mounjaro (tirzepatide) are among the fastest-growing medicines in the world. They are used for type 2 diabetes and, increasingly, for weight management. In England, NHS access to Mounjaro for weight management began phasing in during 2025 (specialist services from March, GP practices from June).

This rapid growth puts pressure on NHS budgets. Decision-makers need to understand how fast these drugs are growing, how much they cost, and what is coming next.

**Main question:** *How fast is the market for diabetes and obesity drugs growing, and how much does it cost the health system?*

## Objectives

1. Measure the growth of GLP-1 prescriptions and costs in England.
2. Identify which molecules dominate the market, and whether tirzepatide (Mounjaro) is taking share from semaglutide (Ozempic/Wegovy).
3. Compare prescribing and cost across regions (ICBs).
4. Estimate how much of the growth is linked to the obesity rollout.
5. Estimate the cost of GLP-1 drugs to the NHS over the next 12 months if current trends continue.
6. Analyse the clinical trials pipeline to understand future competition.
7. Provide evidence-based business recommendations.

**Audience:** non-technical stakeholders, such as NHS budget managers or a pharma commercial team.

---

## Key findings

1. **Fast growth.** Monthly GLP-1 prescriptions grew by **50%** in 18 months (from 351K to 526K items). Monthly cost almost **tripled**, from £34M to £98M (+188%). Total cost over the period: **£1.26 billion**.
2. **Price, not just volume.** Most of the cost growth comes from the **Mounjaro list price increase in September 2025**. That month, items rose 24% but cost rose 119%, and the average cost per item went from about £97 to £172.
3. **Mounjaro is taking over.** Tirzepatide (Mounjaro) grew from **48% to 65%** of all GLP-1 items. Semaglutide (Ozempic/Wegovy) fell from 36% to 27%, and dulaglutide (Trulicity) halved, from 15% to 7%.
4. **The obesity rollout is visible in the data.** The data does not say why Mounjaro was prescribed, but two kinds of evidence point to weight management:
   - Mounjaro items grew well above the pre-rollout baseline (March–May 2025). Up to about **46%** of Mounjaro items in August 2026 may be for obesity (upper-bound estimate).
   - Starting doses (2.5mg) increased significantly after the rollout (Welch t-test, **p = 0.019**), a sign of new patients starting treatment.
5. **Cost will keep rising.** If the trend since September 2025 continues, GLP-1 drugs will cost the NHS about **£1.30 billion over the next 12 months**, 26% more than in the last 12 months (£1.03 billion).
6. **Competition is coming.** ClinicalTrials.gov lists **1,282** interventional GLP-1 trials since 2016, and new trials per year more than tripled between 2022 and 2026. There are **40 active Phase 3 trials** for new molecules: Eli Lilly 23 (oral orforglipron, retatrutide), Novo Nordisk 9 (cagrilintide), Boehringer Ingelheim 4 (survodutide) and Chinese sponsors 4 (mazdutide, ecnoglutide).

## Business recommendations

1. **Budget for price, not only for patients.** Plan for around £1.3 billion in the next 12 months, and track cost per item and price changes, not only prescription volume.
2. **Reduce dependence on one product.** With Mounjaro at 65% of the market, the NHS is exposed to one manufacturer's pricing decisions. Price agreements and switching options should be part of procurement.
3. **Record why GLP-1s are prescribed.** Adding the indication (diabetes vs. obesity) to prescribing data would let the NHS measure the real cost of the obesity programme instead of estimating it.
4. **Prepare for the next wave.** New molecules, including the first oral options, are in Phase 3. More competition in the coming years is an opportunity to negotiate lower prices.

---

## Data

### Main dataset: English Prescribing Dataset (EPD) with SNOMED code

- **Source:** NHS Business Services Authority (NHSBSA) Open Data Portal
- **Link:** https://opendata.nhsbsa.net/dataset/english-prescribing-dataset-epd-with-snomed-code
- **Licence:** Open Government Licence v3.0
- **Content:** every prescription issued by NHS primary care prescribers in England and dispensed in the community, published monthly. Includes the GP practice, region (ICB), drug, number of items, quantity and cost.
- **Access method:** NHS Open Data API (`datastore_search_sql`), filtered to GLP-1 substances only.
- **Period analysed:** March 2025 – August 2026 (18 months, 1.9M rows)

**Drugs included (`BNF_CHEMICAL_SUBSTANCE`):**

| Substance | Brand names | Main use |
|---|---|---|
| Semaglutide | Ozempic, Wegovy, Rybelsus | Diabetes (Ozempic, Rybelsus), obesity (Wegovy) |
| Tirzepatide | Mounjaro | Diabetes and obesity |
| Liraglutide | Victoza, Saxenda | Diabetes (Victoza), obesity (Saxenda) |
| Dulaglutide | Trulicity | Diabetes |
| Exenatide | Byetta, Bydureon | Diabetes |

**Brand assignment when only the substance name is prescribed:**

Many prescriptions are written with the substance name instead of a brand. A brand was assigned only where a single product exists for that substance or form:

- **Tirzepatide** → Mounjaro (only tirzepatide product). Indication: diabetes and obesity (same product licensed for both).
- **Dulaglutide** → Trulicity (only dulaglutide product). Indication: diabetes.
- **Semaglutide tablets** → Rybelsus (only oral semaglutide). Indication: diabetes.
- **Semaglutide injections** (generic name) → could be Ozempic (diabetes) or Wegovy (obesity). Not assigned: labelled "Semaglutide injection (generic name)", indication "Unclear".
- **Liraglutide** (generic name) → could be Victoza (diabetes) or Saxenda (obesity). Not assigned: labelled "Liraglutide (generic name)", indication "Unclear".

### Second dataset: ClinicalTrials.gov

- **Source:** ClinicalTrials.gov API v2 (https://clinicaltrials.gov/data-api/api)
- **Content:** clinical trials for obesity, overweight and type 2 diabetes involving current GLP-1 drugs and new molecules in development (orforglipron, retatrutide, cagrilintide, survodutide, mazdutide, ecnoglutide, danuglipron).
- **Filters:** interventional trials only (testing a treatment), starting in 2016 or later. Result: 1,282 trials.

---

## Data decisions and limitations

- **Period starts in March 2025.** Months before March 2025 returned no GLP-1 records through the NHS API for the SNOMED dataset. The analysis still includes 3 months before and 15 months after the GP rollout of Mounjaro for weight management (June 2025).
- **September 2026 excluded.** The NHSBSA published a data quality alert for the September 2026 file (overstated "Nationally Unidentified" records), so the analysis ends in August 2026.
- **Unidentified practices.** 1,057 rows (0.05%) come from prescriptions where the practice could not be identified (`UNIDENTIFIED = Y`). Most still have an ICB; only 289 rows (0.02%) have no known location. All rows are kept for national totals, the 289 are excluded from regional analysis, and all 1,057 from practice-level analysis.
- **Primary care only.** The EPD covers prescriptions from GP practices dispensed in the community. Hospital, specialist and private prescriptions (e.g. online pharmacies) are not included, so the real market is larger than what this data shows.
- **Mounjaro indication.** Mounjaro is the same product for diabetes and obesity, and the EPD records what was prescribed, not why. The share used for obesity is therefore estimated, using a pre-rollout baseline (March–May 2025) as an upper bound and the trend in starting doses (2.5mg) as supporting evidence.
- **Mounjaro price increase (September 2025).** Eli Lilly raised the UK list price of Mounjaro from 1 September 2025, and NHS reimbursement prices were updated to match. Most of the cost growth over the period is therefore a price effect, not only higher volume. The dip in items in August 2025 followed by a spike in September is likely a timing effect (prescriptions dispensed earlier or later around the price change).
- **List price vs. real cost.** `actual_cost` reflects list/reimbursement prices. The NHS has a confidential agreement with the manufacturer for Mounjaro, so the real net cost to the NHS is likely lower than the figures shown.
- **Forecast method and confidence.** The 12-month cost forecast uses only the months after the price change (September 2025 – August 2026), so the one-off price increase does not distort the trend. Cost increased by about £1.6 million per month on average. This is a simple linear estimate based on 12 months of data and does not include future price changes, further expansion of the obesity rollout or confidential NHS discounts.
- **Prescribed generically vs. generic product.** The column `prescribed_generically` indicates whether the prescription was written using the substance name (Yes) or a brand name (No). It does not mean a cheaper generic product was dispensed: for semaglutide, tirzepatide and dulaglutide there are no generic versions.
- **Cost precision.** `actual_cost` is kept with full precision in the data and rounded only when displayed, to avoid cumulative rounding errors across almost 2 million rows.
- **API row limit.** Months with more than 32,000 rows are returned by the API as compressed CSV files (`gc_urls`), which are read directly in the data collection notebook.
- **Clinical trials.** Trial counts by year are based on the start date, and trials planned for 2027 or later are excluded from the yearly trend. Registration on ClinicalTrials.gov does not mean a drug will reach the market.

---

## Approach

This project follows the Business Analytics track, and the main analysis is done in Python.

1. **Data collection:** download GLP-1 prescriptions from the NHS API and clinical trials from the ClinicalTrials.gov API.
2. **Cleaning and validation:** data types, missing values, duplicates, inconsistent names, brand and indication assignment.
3. **Exploratory analysis:** growth trends, market share by molecule, regional patterns.
4. **Analysis:** obesity rollout (baseline estimate and hypothesis test on starting doses), 12-month cost forecast, clinical trials pipeline.
5. **Dashboard:** an interactive Streamlit web app of the NHS market, with filters by period, region, ICB, substance and brand.
6. **Recommendations:** 4 evidence-based business recommendations.

**Level of analysis:** the main analysis (growth, market share, regional comparison) is done by **active substance** (`bnf_chemical_substance`), because every row has a substance, so the data is complete and consistent. The **indication** (diabetes vs. obesity) is used as a secondary insight only, where it can be identified from the brand or product form, and the share of items with an "Unclear" indication is always reported.

**Notebooks:**

| Notebook | What it does |
|---|---|
| `01_data_collection_and_cleaning.ipynb` | Downloads GLP-1 prescriptions from the NHS API, cleans them, assigns brand and indication |
| `02_analysis.ipynb` | Growth, indication, market share, regions, obesity rollout (baseline + t-test), cost forecast |
| `03_clinicaltrials_analysis.ipynb` | Downloads and analyses GLP-1 clinical trials from ClinicalTrials.gov |
| `04_dashboard_data.ipynb` | Creates the small summary files used in the Streamlit dashboard |

**Streamlit app:** `app/streamlit_app.py` shows the KPIs (items, cost, growth, 12-month forecast), monthly items and cost, market share by substance, items by indication, the top 10 ICBs by cost and the cost forecast. The substance and brand filters limit each other, so only combinations that exist can be selected. The forecast always covers all of England.

---

## Project structure

```
glp-1_boom/
│
├── data/
│   ├── raw/            # raw data downloaded from the APIs (not on GitHub)
│   └── clean/          # cleaned data and dashboard summary files
│
├── notebooks/          # Jupyter notebooks 01–04
├── app/
│   ├── streamlit_app.py   # Streamlit dashboard
│   └── requirements.txt   # packages for Streamlit Community Cloud
├── .streamlit/
│   └── config.toml        # dashboard theme (colours)
├── figures/            # charts used in the presentation
├── slides/             # final presentation
├── src/                # helper code
│
├── README.md
├── .gitignore
├── .python-version
├── pyproject.toml
└── uv.lock
```

---

## Installation

This project uses [uv](https://docs.astral.sh/uv/) to manage the Python environment.

```bash
# 1. Clone the repository
git clone https://github.com/catarina-bm/glp-1_boom.git
cd glp-1_boom

# 2. Create the environment and install dependencies
uv sync

# 3. Open Jupyter
uv run jupyter lab

# 4. Run the dashboard locally (opens at http://localhost:8501)
uv run streamlit run app/streamlit_app.py
```

---

## How to reproduce the results

The raw data and the large clean file are not stored on GitHub because of their size. They are recreated by running the notebooks in order:

1. `01_data_collection_and_cleaning.ipynb` downloads the GLP-1 prescriptions (March 2025 – August 2026) to `data/raw/epd_glp1_2025_2026.csv` (skipped if the file already exists; the first download takes a few minutes), cleans them and saves `data/clean/glp1_clean.csv`.
2. `02_analysis.ipynb` runs the main analysis.
3. `03_clinicaltrials_analysis.ipynb` downloads the trials to `data/raw/clinical_trials_glp1.csv` (skipped if it already exists) and analyses the pipeline.
4. `04_dashboard_data.ipynb` creates `data/clean/glp1_dashboard.csv` and `data/clean/glp1_cost_forecast.csv` for the dashboard. These two small files are on GitHub, so the Streamlit app runs without running the other notebooks first.

---

## Author

Catarina Braga Macedo – Data Analyst, December 2026
