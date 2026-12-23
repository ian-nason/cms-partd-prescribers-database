# CMS Medicare Part D Prescribers by Provider, CY2013-2024 — data dictionary

Source: CMS, "Medicare Part D Prescribers - by Provider" annual public-use files, CY2013-2024 (https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers/medicare-part-d-prescribers-by-provider). Methodology: https://data.cms.gov/sites/default/files/2026-05/MUP_DPR_RY26_20260421_Methodology_508.pdf

Grain: one row per prescriber NPI (`Prscrbr_NPI`, kept as 10-character TEXT) per calendar-year table, verified unique in every edition. `prescribers_by_provider` is a UNION ALL BY NAME view over the 12 annual tables. Row provenance appended per row: `source_year` (INTEGER) and `source_dataset_id` (CMS data-api dataset UUID).

All source columns are exact VARCHAR copies of the official CSV values. Blank cells ('') are CMS values (primary suppression of counts 1-10 and counter-suppression; see the suppression flags), kept distinct from zeros; no source column contains NULL. Cast measures explicitly for arithmetic.

Units - keep these apart, they are different things:
- `Tot_Clms` - Part D claim count (prescription fills incl. refills); `Tot_30day_Fills` - 30-day standardized fill count; `Tot_Day_Suply` - total days' supply; `Tot_Benes` - distinct beneficiaries (suppressed 1-10 -> blank).
- `Tot_Drug_Cst` - GROSS drug cost in US dollars: ingredient cost + dispensing fee + sales tax, paid by any combination of Medicare, the plan, the beneficiary and third parties. It is NOT net plan spending (no manufacturer rebates/DIR), NOT a payment from the Medicare Trust Fund, and NOT prescriber reimbursement.
- Subgroup blocks (GE65_*, Brnd_/Gnrc_/Othr_, MAPD_/PDP_, LIS_/NonLIS_, Opioid_*, Opioid_LA_*, Antbtc_*, Antpsyct_GE65_*) repeat claims/fills/cost/supply/beneficiary measures for that subgroup; `*_Sprsn_Flag` = '*' marks primary suppression (1-10) and '#' counter-suppression of the next-lowest category. Do not derive suppressed values by subtraction.
- `Bene_*` demographic counts and `Bene_Avg_Risk_Scre` describe the prescriber's Part D patient mix (beneficiary counts across drugs/rows are NOT additive populations).

Prescriber demographics (name, credentials, address, entity code) come from NPPES as of the end of the year after the data year. `Prscrbr_Type` + `Prscrbr_Type_Src` give the specialty and its source.

Source hashes are in the `sources` table (raw CSVs not retained; deterministic gzip archives are published under sources/ in the dataset repo).

## prescribers_by_provider_2013

Medicare Part D Prescribers - by Provider : 2013-12-03

Rows: 1,049,299

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | 10 Park Pharmacy Inc. |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Burdick Expy W |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | (Johnson City) Mountain Home |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% | Acupuncturist |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2013 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | b220b86f-30f6-4196-ab70-72fc209aae94 |  |

## prescribers_by_provider_2014

Medicare Part D Prescribers - by Provider : 2014-12-03

Rows: 1,072,978

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Viles |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Burdick Expy W |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | (Johnson City) Mountain Home |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% | Acupuncturist |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2014 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | f342f282-97d5-4c96-bc8a-7e8987c2e379 |  |

## prescribers_by_provider_2015

Medicare Part D Prescribers - by Provider : 2015-12-03

Rows: 1,102,253

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | &h'S)u |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | /Waldport |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% | Acupuncturist |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2015 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | d3e63361-723e-45ae-a8c5-c4de4ca0152a |  |

## prescribers_by_provider_2016

Medicare Part D Prescribers - by Provider : 2016-12-03

Rows: 1,131,550

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | &h'S)u |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% | Acupuncturist |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2016 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 5ca8ef44-a61c-496b-b82a-424851316264 |  |

## prescribers_by_provider_2017

Medicare Part D Prescribers - by Provider : 2017-12-03

Rows: 1,162,898

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Rezagholi Baigi |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AA |  |
| Prscrbr_Type | VARCHAR | 0.0% | Acupuncturist |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 10.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% | 0.146 |  |
| source_year | INTEGER | 0.0% | 2017 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 1233b56f-b7b2-4ee0-9d9c-94b74b7fdc79 |  |

## prescribers_by_provider_2018

Medicare Part D Prescribers - by Provider : 2018-12-03

Rows: 1,204,935

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Rezagholi Baigi |  |
| Prscrbr_First_Name | VARCHAR | 0.0% | 'David |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% |  |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% |  |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AA |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 10.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% | 0.143 |  |
| source_year | INTEGER | 0.0% | 2018 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 0b4a3f5a-9cc0-4f61-a2a9-34945b85d84b |  |

## prescribers_by_provider_2019

Medicare Part D Prescribers - by Provider : 2019-12-03

Rows: 1,240,595

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Venkataramanan |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AA |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% | 0.13799999999999998 |  |
| source_year | INTEGER | 0.0% | 2019 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 1f0bef67-2dae-460d-ac47-02866bb3a4bb |  |

## prescribers_by_provider_2020

Medicare Part D Prescribers - by Provider : 2020-12-03

Rows: 1,255,175

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A'Belle |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AA |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2020 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 265b3d0b-495d-424c-a204-5e3b86e4e6d0 |  |

## prescribers_by_provider_2021

Medicare Part D Prescribers - by Provider : 2021-12-03

Rows: 1,287,454

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A'Belle |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% | # 1 Jefferson Barracks |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | S |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 10.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2021 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 838f7a4c-0423-4370-8227-588ce9b94b93 |  |

## prescribers_by_provider_2022

Medicare Part D Prescribers - by Provider : 2022-12-03

Rows: 1,332,309

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A'Bodjedi |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% |  |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | Claim-Specialty |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 10.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2022 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | adcdaca6-0c9c-485f-af21-1abc16104d6c |  |

## prescribers_by_provider_2023

Medicare Part D Prescribers - by Provider : 2023-12-03

Rows: 1,380,665

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Foley |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% |  |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | , Greensboro |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | Claim-Specialty |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 10.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2023 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 42888afe-3b85-4a61-a4ee-091f00bd62bc |  |

## prescribers_by_provider_2024

Medicare Part D Prescribers - by Provider : 2024-12-03

Rows: 1,416,883

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| Prscrbr_NPI | VARCHAR | 0.0% | 1003000126 | prescriber NPI (10-char text); joins cms-partd provider-and-drug detail, cms-medicare.providers and NPPES-derived datasets |
| Prscrbr_Last_Org_Name | VARCHAR | 0.0% | A Foley |  |
| Prscrbr_First_Name | VARCHAR | 0.0% |  |  |
| Prscrbr_MI | VARCHAR | 0.0% |  |  |
| Prscrbr_Crdntls | VARCHAR | 0.0% |  |  |
| Prscrbr_Ent_Cd | VARCHAR | 0.0% | I |  |
| Prscrbr_St1 | VARCHAR | 0.0% |  |  |
| Prscrbr_St2 | VARCHAR | 0.0% |  |  |
| Prscrbr_City | VARCHAR | 0.0% | 00612 |  |
| Prscrbr_State_Abrvtn | VARCHAR | 0.0% | AA |  |
| Prscrbr_State_FIPS | VARCHAR | 0.0% |  | state FIPS code; joins census/state reference tables |
| Prscrbr_Zip5 | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA | VARCHAR | 0.0% |  |  |
| Prscrbr_RUCA_Desc | VARCHAR | 0.0% |  |  |
| Prscrbr_Cntry | VARCHAR | 0.0% | AE |  |
| Prscrbr_Type | VARCHAR | 0.0% |  |  |
| Prscrbr_Type_Src | VARCHAR | 0.0% | Claim-Specialty |  |
| Tot_Clms | VARCHAR | 0.0% | 100.0 |  |
| Tot_30day_Fills | VARCHAR | 0.0% | 100.0 |  |
| Tot_Drug_Cst | VARCHAR | 0.0% | 0.0 |  |
| Tot_Day_Suply | VARCHAR | 0.0% | 100.0 |  |
| Tot_Benes | VARCHAR | 0.0% |  |  |
| GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| GE65_Tot_30day_Fills | VARCHAR | 0.0% |  |  |
| GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| GE65_Tot_Day_Suply | VARCHAR | 0.0% |  |  |
| GE65_Bene_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Brnd_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Clms | VARCHAR | 0.0% |  |  |
| Brnd_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Gnrc_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Gnrc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Othr_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Othr_Tot_Clms | VARCHAR | 0.0% |  |  |
| Othr_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| MAPD_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Clms | VARCHAR | 0.0% |  |  |
| MAPD_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| PDP_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| PDP_Tot_Clms | VARCHAR | 0.0% |  |  |
| PDP_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| LIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| LIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| LIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| NonLIS_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| NonLIS_Tot_Clms | VARCHAR | 0.0% |  |  |
| NonLIS_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Clms | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Suply | VARCHAR | 0.0% |  |  |
| Opioid_LA_Tot_Benes | VARCHAR | 0.0% |  |  |
| Opioid_LA_Prscrbr_Rate | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antbtc_Tot_Benes | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Sprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Clms | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Drug_Cst | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Bene_Suprsn_Flag | VARCHAR | 0.0% |  |  |
| Antpsyct_GE65_Tot_Benes | VARCHAR | 0.0% |  |  |
| Bene_Avg_Age | VARCHAR | 0.0% | 1.0 |  |
| Bene_Age_LT_65_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_65_74_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_75_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Age_GT_84_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Feml_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Male_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Wht_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Black_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Api_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Hspnc_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Natind_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Race_Othr_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Dual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Ndual_Cnt | VARCHAR | 0.0% |  |  |
| Bene_Avg_Risk_Scre | VARCHAR | 0.0% |  |  |
| source_year | INTEGER | 0.0% | 2024 | calendar year of the edition; joins across annual tables |
| source_dataset_id | VARCHAR | 0.0% | 14d8e8a9-7e9b-4370-a044-bf97c46b4b44 |  |

## sources

Pinned source identity: one row per ingested CMS public-use CSV (URL, version tag, SHA-256, bytes, data-api UUID; raw CSVs not retained, gzip archives published under sources/)

Rows: 12

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| table_name | VARCHAR | 0.0% | prescribers_by_provider_2013 |  |
| year | INTEGER | 0.0% | 2013 |  |
| version_tag | VARCHAR | 0.0% | RY21_P04_V20 |  |
| api_id | VARCHAR | 0.0% | 0b4a3f5a-9cc0-4f61-a2a9-34945b85d84b |  |
| api_id_alias | VARCHAR | 91.7% | 2d38b6fd-f7a9-4edd-98f6-06ae3b4d1b8c |  |
| url | VARCHAR | 0.0% | https://data.cms.gov/sites/default/files/2026-08/0cdbfc0d-257d-4eb0-bcc8-71e5... |  |
| csv_sha256 | VARCHAR | 0.0% | 124f97622c8e59bbd47ed7519593133792cf577f6f1b35b2f30b37ee8ed0ce32 |  |
| csv_bytes | BIGINT | 0.0% | 563829008 |  |
| gzip_sha256 | VARCHAR | 0.0% | 1b1bff2e818e12fbb10312c424ad338370965848ce74ebb65265f876b4868b2e |  |
| gzip_bytes | BIGINT | 0.0% | 176785672 |  |
| retrieved_utc | VARCHAR | 0.0% | 2026-12-23T01:46:41Z |  |
| raw_retained | BOOLEAN | 0.0% | false |  |
