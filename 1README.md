# The GLP-1 Boom: Ozempic, Wegovy and Mounjaro in England

Business analytics capstone project (Ironhack Data Analytics Bootcamp). It uses real, open NHS prescribing data to measure how fast GLP-1 drugs are growing in England, what they cost the NHS, and what is coming next in the clinical trials pipeline.

**Main question:** *How fast is the market for diabetes and obesity drugs growing, and how much does it cost the health system?*

**Dashboard:** [Tableau Public](LINK_TO_BE_ADDED)

## Business problem

GLP-1 drugs (Ozempic, Wegovy, Mounjaro) are among the fastest-growing medicines in the world, used for type 2 diabetes and, increasingly, for weight management. In 2025 the NHS in England started rolling out Mounjaro for weight management, and in September 2025 its UK list price went up. NHS budget managers and pharma commercial teams need to know how fast this market is growing, what is driving the cost, and what to expect next.

## Key findings

1. **Fast growth.** Monthly GLP-1 prescriptions grew by **50%** in 18 months (from 351K to 526K items). Monthly cost almost **tripled**, from £34M to £98M (+188%). The total cost over the period was **£1.26 billion**.
2. **Price, not just volume.** Most of the cost growth comes from the **Mounjaro list price increase in September 2025**: that month, items rose 24% but cost rose 119%, and the average cost per item went from about £97 to £172.
3. **Mounjaro is taking over.** Tirzepatide (Mounjaro) grew from **48% to 65%** of all GLP-1 items. Semaglutide (Ozempic/Wegovy) fell from 36% to 27%, and dulaglutide (Trulicity) halved, from 15% to 7%.
4. **The obesity rollout is visible in the data.** Prescription data does not say why Mounjaro was prescribed. Two kinds of evidence point to weight management, though:
   - Mounjaro items grew well above the pre-rollout baseline (March–May 2025). Up to about **46%** of Mounjaro items in August 2026 may be for obesity, an upper-bound estimate.
   - Starting doses (2.5mg) increased significantly after the rollout (t-test, p = 0.019), a sign of new patients starting treatment.
5. **Cost will keep rising.** If the trend since September 2025 continues, GLP-1 drugs will cost the NHS about **£1.30 billion over the next 12 months**, 26% more than the last 12 months (£1.03 billion).
6. **Competition is coming.** ClinicalTrials.gov lists **1,282** interventional GLP-1 trials since 2016, and the number of new trials per year more than tripled between 2022 and 2026. There are **40 active Phase 3 trials** for new molecules: 23 from Eli Lilly (oral orforglipron, retatrutide), 9 from Novo Nordisk (cagrilintide), 4 from Boehringer Ingelheim (survodutide) and 4 from Chinese sponsors (mazdutide, ecnoglutide).

## Business recommendations

1. **Budget for price, not only for patients.** Plan for around £1.3 billion in the next 12 months, and use cost per item and price changes, not only prescription volume, to forecast spending.
2. **Reduce dependence on one product.** With Mounjaro at 65% of the market, the NHS is exposed to a single manufacturer's pricing decisions. Price agreements and switching options should be part of procurement.
3. **Record why GLP-1s are prescribed.** Adding the indication (diabetes vs. obesity) to prescribing data would let the NHS measure the real cost of the obesity programme, instead of estimating it.
4. **Prepare for the next wave.** New molecules, including the first oral options, are in Phase 3 and could reach the market in the next few years. More competition is an opportunity to negotiate lower prices.

## Data

| Dataset | Source | Use |
|---|---|---|
| English Prescribing Dataset (EPD) with SNOMED code | [NHSBSA Open Data Portal](https://opendata.nhsbsa.net/dataset/english-prescribing-dataset-epd-with-snomed-code) (Open Government Licence v3.0) | GLP-1 prescriptions in NHS primary care, March 2025 – August 2026 (1.9M rows) |
| ClinicalTrials.gov API v2 | [clinicaltrials.gov](https://clinicaltrials.gov/data-api/api) | GLP-1 clinical trials pipeline, 2016 onwards |

**Drugs included:** semaglutide (Ozempic, Wegovy, Rybelsus), tirzepatide (Mounjaro), liraglutide (Victoza, Saxenda), dulaglutide (Trulicity) and exenatide (Byetta, Bydureon).

## Data decisions and limitations

- **Period:** March 2025 – August 2026. Earlier months returned no GLP-1 records through the API. September 2026 was excluded because of an NHSBSA data quality alert.
- **Primary care only:** hospital, specialist and private (online pharmacy) prescriptions are not included, so the real market is larger.
- **List price vs. real cost:** costs are list/reimbursement prices. The NHS has a confidential discount agreement for Mounjaro, so the real net cost is likely lower.
- **Indication:** Mounjaro is the same product for diabetes and obesity, and the data records what was prescribed, not why. The obesity share is an estimate. Semaglutide and liraglutide prescribed by substance name (not brand) are labelled "Unclear" (3% of items).
- **Forecast:** a simple linear trend based on the 12 months after the price change. It does not include future price changes, further obesity rollout or confidential discounts.
- **Unidentified practices:** 0.05% of rows have no practice; they are kept in national totals and excluded from regional analysis where the location is unknown.

## Approach

The project follows the Business Analytics track, adapted (with instructor approval) so the analysis is done in Python with a Tableau dashboard, without a SQL database.

| Notebook | What it does |
|---|---|
| `01_data_collection_and_cleaning.ipynb` | Downloads GLP-1 prescriptions from the NHS API, cleans them, assigns brand and indication |
| `02_analysis.ipynb` | Growth, indication, market share, regions, obesity rollout (baseline + t-test), cost forecast |
| `03_clinicaltrials_analysis.ipynb` | Downloads and analyses GLP-1 trials from ClinicalTrials.gov |
| `04_dashboard_data.ipynb` | Builds the small summary files used in Tableau |

## Project structure

```
glp-1_boom/
├── data/
│   ├── raw/        # raw downloads (not on GitHub, recreated by the notebooks)
│   └── clean/      # clean data + dashboard summary files
├── notebooks/      # notebooks 01–04
├── figures/        # charts used in the presentation
├── slides/         # final presentation
├── dashboard/      # Tableau workbook
├── README.md
├── pyproject.toml
└── uv.lock
```

## How to reproduce

This project uses [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/catarina-bm/glp-1_boom.git
cd glp-1_boom
uv sync
uv run jupyter lab
```

Run the notebooks in order (01 → 04). The raw and large clean files are not on GitHub because of their size; the notebooks download and recreate them (the first download takes a few minutes).

## Author

Catarina, Ironhack Data Analytics Bootcamp, December 2026
