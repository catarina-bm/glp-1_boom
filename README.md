# The GLP-1 Boom: Ozempic, Wegovy and Mounjaro in England

Business analytics capstone project (Ironhack Data Analytics Bootcamp) analysing the growth and cost of GLP-1 drugs in NHS primary care in England, using real, open NHS prescribing data.

---

## Business problem

GLP-1 drugs such as Ozempic, Wegovy (semaglutide) and Mounjaro (tirzepatide) are among the fastest-growing medicines in the world. They are used for type 2 diabetes and, increasingly, for weight management. In England, NHS access to Mounjaro for weight management began phasing in during June 2025.

This rapid growth puts pressure on NHS budgets. Decision-makers need to understand how fast these drugs are growing, how much they cost, and whether access is consistent across regions.

**Main question:** *How fast is the market for diabetes and obesity drugs growing, and how much does it cost the health system?*

## Objectives

1. Measure the growth of GLP-1 prescriptions and costs in England.
2. Identify which molecules dominate the market, and whether tirzepatide (Mounjaro) is taking share from semaglutide (Ozempic/Wegovy).
3. Compare prescribing across regions (ICBs) and check whether it matches diabetes prevalence.
4. Estimate the cost of GLP-1 drugs to the NHS over the next 12 months if current trends continue.
5. Provide evidence-based business recommendations.

**Audience:** non-technical stakeholders, such as NHS budget managers or a pharma commercial team.

---

## Data

### Main dataset: English Prescribing Dataset (EPD) with SNOMED code

- **Source:** NHS Business Services Authority (NHSBSA) Open Data Portal
- **Link:** https://opendata.nhsbsa.net/dataset/english-prescribing-dataset-epd-with-snomed-code
- **Licence:** Open Government Licence v3.0
- **Content:** every prescription issued by NHS primary care prescribers in England and dispensed in the community, published monthly. Includes the GP practice, region (ICB), drug, number of items, quantity and cost.
- **Access method:** NHS Open Data API (`datastore_search_sql`), filtered to GLP-1 substances only.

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

**Period analysed:** March 2025 – August 2026 (18 months)

### Additional datasets (planned)

- **Patients Registered at a GP Practice (NHS):** to calculate prescriptions and costs per 1,000 patients.
- **Quality and Outcomes Framework (QOF) (NHS):** diabetes prevalence, to compare prescribing with need.

---

## Data decisions and limitations

- **Period starts in March 2025.** Months before March 2025 returned no GLP-1 records through the NHS API for the SNOMED dataset. The analysis therefore covers March 2025 – August 2026. This still includes 3 months before and 15 months after the NHS rollout of Mounjaro for weight management (June 2025).
- **September 2026 excluded.** The NHSBSA published a data quality alert for the September 2026 file (overstated "Nationally Unidentified" records), so the analysis ends in August 2026.
- **Unidentified practices.** 1,057 rows (0.05%) come from prescriptions where the practice could not be identified (`UNIDENTIFIED = Y`). Most still have an ICB; only 289 rows (0.02%) have no known location. All rows are kept for national totals, the 289 are excluded from regional analysis, and all 1,057 from practice-level analysis.
- **Primary care only.** The EPD covers prescriptions from GP practices dispensed in the community. Hospital, specialist and private prescriptions (e.g. online pharmacies) are not included, so the real market is larger than what this data shows.
- **Forecast confidence.** With 18 months of data, trends and comparisons are reliable, but the 12-month cost forecast should be treated as an estimate.
- **API row limit.** Months with more than 32,000 rows are returned by the API as compressed CSV files (`gc_urls`), which are read directly in the data collection notebook.
- **Prescribed generically vs. generic product.** The column `prescribed_generically` indicates whether the prescription was written using the substance name (Yes) or a brand name (No). It does not indicate that a cheaper generic product was dispensed. For semaglutide, tirzepatide and dulaglutide there are no generic versions, so the branded product is dispensed either way. The dataset does not show which product the pharmacy actually dispensed.
- **Cost precision.** `actual_cost` is kept with full precision in the data, because rounding each row before summing almost 2 million rows would introduce cumulative errors. Values are rounded to two decimals only when displayed (tables, charts and the dashboard).

---

## Approach

This project follows the Business Analytics track, adapted (with instructor approval) so that the main analysis is done in Python instead of a SQL database.

1. **Data collection:** download GLP-1 prescriptions from the NHS API.
2. **Cleaning and validation:** check data types, missing values, duplicates and inconsistent names.
3. **Exploratory analysis:** growth trends, market share by molecule, regional patterns.
4. **Analysis:** rates per 1,000 patients, prescribing vs. diabetes prevalence, cost forecast.
5. **Dashboard:** interactive dashboard in Tableau (or Streamlit).

**Level of analysis:** the main analysis (growth, market share, regional comparison) is done by **active substance** (`bnf_chemical_substance`), because every row has a substance, so the data is complete and consistent. The **indication** (diabetes vs. obesity) is used as a secondary insight only, where it can be identified from the brand or product form. The substance alone cannot determine the indication (e.g. semaglutide can be Ozempic for diabetes or Wegovy for obesity), so the share of items with an "Unclear" indication is always reported.
6. **Recommendations:** 3–4 evidence-based business recommendations.

---

## Project structure

```
glp-1_boom/
│
├── data/
│   ├── raw/            # raw data downloaded from the API (not on GitHub)
│   └── clean/          # cleaned datasets
│
├── notebooks/          # Jupyter notebooks (collection, cleaning, analysis)
├── figures/            # charts used in the presentation
├── slides/             # final presentation
├── dashboard/          # Tableau / Streamlit dashboard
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
```

---

## How to reproduce the results

The raw data is not stored on GitHub because of its size (`data/raw/` is in `.gitignore`).

1. Run `notebooks/01_data_collection_and_cleaning.ipynb`. It downloads the GLP-1 prescriptions from the NHS API (March 2025 – August 2026) and saves them to `data/raw/epd_glp1_2025_2026.csv` (skipped if the file already exists; the first download takes a few minutes). It then cleans the data and saves `data/clean/glp1_clean.csv`.
2. Run `notebooks/02_analysis.ipynb`.

Both `data/raw/` and the CSV files in `data/clean/` are excluded from GitHub because of their size, and are recreated by running the first notebook.

---

## Key findings

*To be completed.*

## Business recommendations

*To be completed.*

---

## Author

Catarina Braga Macedo – Ironhack Data Analytics Bootcamp, December 2026
