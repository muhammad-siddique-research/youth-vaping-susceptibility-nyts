# Beyond Binary Susceptibility
### Distinguishing Uncertainty From Affirmative Willingness to Vape Among U.S. Adolescents

**Muhammad Siddique** · [Research portfolio](https://muhammad-siddique-research.github.io/) · [FDA survey archive](https://www.fda.gov/tobacco-products/youth-and-tobacco/national-youth-tobacco-survey-nyts)

What happens when a questionnaire counts “probably not” alongside “probably yes”? This project compares responses to a hypothetical offer of an e-cigarette from a best friend with expectations of future use.

| Among never-users who firmly ruled out use next year | 2024 | 2025 |
|---|---:|---:|
| Valid offer responses, unweighted | 19,865 | 16,108 |
| Any answer except definitely not | 10.98% | 10.36% |
| Probably or definitely yes | 0.72% | 0.61% |

Percentages are survey-weighted. A qualified refusal does not establish willingness or later use. Differences between prompts cannot isolate peer influence.

## Start here

1. Download [NYTS_Replication.ipynb](NYTS_Replication.ipynb) and upload it to [Google Colab](https://colab.research.google.com/). Run all cells. The notebook contains the analysis scripts and works without a GitHub login once downloaded.
2. Inspect the [2024 estimates](results/estimates_2024.csv), [2025 estimates](results/estimates_2025.csv) and [validation log](validation.txt).
3. Review the [evidence register](Evidence_register.md) and limitations below. The notebook is a snapshot. Use the Python scripts for development.

**Transparency.** OpenAI ChatGPT assisted with research design, code, analysis and writing. This exploratory project is not peer reviewed. It includes no participant-level files or job application documents.
Exploratory secondary analysis, December 2026. There are no simulated survey outcomes. No UVA affiliation or endorsement is implied.

## Execute
Unzip into a writable folder. In a Python 3.12 virtual environment, from that folder run

    python -m pip install -r requirements.txt
    python run.py

Allow 2 GB free memory. Tested on Python 3.12.16. The runner downloads two FDA archives once and runs analysis and validation. For offline use install dependencies and save the original archives as data/2024.zip and data/2025.zip. No student files are bundled. Download from https://www.fda.gov/tobacco-products/youth-and-tobacco/national-youth-tobacco-survey-nyts under the year-specific SAS links. Both ZIP versions must match hashes.txt. A mismatch requires a new review. Do not remove the check. Extract.py (lowercase filename) reads only the SAS member into memory, then retains analysis fields in chunks. No SAS license is needed.

## Interpretation
results/estimates_YEAR.csv contains unweighted domain n, weighted proportions or differences, standard errors, two-sided 95% pointwise limits and design df. Multiply estimate, se, low and high by 100 for percentages or points. p and holm are supplied for H1-H3 only. Use CSV for full precision. A zero printed by audit.txt is rounding.
* nonfirm includes all offer answers except a definite no. prob_no and affirmative partition that rate. HS and MS use grades 9–12 and 6–8. Bounds vary missing offer answers in the known firm-next-year domain only.
* H1 uses nonfirm as denominator. H2 is the curiosity difference standardized over grade and sex. H2_all_never removes the next-year condition. H3 is offer minus soon within person. Suffix yes limits the outcome to either affirmative answer. yes_switch is discordance in either direction, not longitudinal change.
* table_YEAR.csv is a joint distribution among never-users with both responses. Codes 1 to 4 run from definitely yes to definitely not. Counts under 10 and corresponding shares are blank. Do not reconstruct small cells.
* audit.txt records the analytic flow. validation.txt compares independent formulas and stratified delete-one-PSU jackknife standard errors for H3. Separate runs from an empty input directory produced identical CSV files. Independent calculations use the same FDA source fields.
* 2024 codebook WT_ANALYSIS nonmissing count 29,681 conflicts with 29,861 positive weights observed. Raw SAS weights used without alteration. Check with FDA before publication.
* The files implement Study 1 only. Study 2 is prospective. No clinical screening or student decisions should rely on these estimates.
