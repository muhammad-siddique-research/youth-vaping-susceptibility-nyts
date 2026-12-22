# Beyond Binary Susceptibility
### Distinguishing Uncertainty From Affirmative Willingness to Vape Among U.S. Adolescents

**Muhammad Siddique** · [Research portfolio](https://muhammad-siddique-research.github.io/) · [FDA data](https://www.fda.gov/tobacco-products/youth-and-tobacco/national-youth-tobacco-survey-nyts)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammad-siddique-research/youth-vaping-susceptibility-nyts/blob/main/NYTS_Replication.ipynb)

What does “probably not” mean when a friend offers an e-cigarette? This exploratory analysis compares two ways of coding the same survey responses. The distinction matters when interpreting a school prevention outcome.

![Broad responses exceeded 10% in both years, while affirmative responses were below 1%.](thresholds.svg)

## Main finding

Among students who had never used an e-cigarette and firmly ruled out use next year, **93.48% in 2024 and 94.11% in 2025 of those who stopped short of a firm refusal still answered “probably not.”** A hypothetical answer cannot establish later initiation or a causal peer effect.

| Survey sample and weighted estimates | 2024 | 2025 |
|---|---:|---:|
| Full public file | 29,861 | 23,630 |
| Eligible respondents with valid offer answers | 19,865 | 16,108 |
| Any response except definitely not | 10.98% | 10.36% |
| Probably or definitely yes | 0.72% | 0.61% |

## Evidence and replication

| Survey | Estimated proportions and contrasts | Joint response distribution |
|---|---|---|
| 2024 | [Estimates](estimates_2024.csv) | [Response table](table_2024.csv) |
| 2025 | [Estimates](estimates_2025.csv) | [Response table](table_2025.csv) |

[Executed notebook](NYTS_Replication.ipynb) · [Validation](validation.txt) · [Audit](audit.txt) · [Literature](Evidence_register.md) · [Archive checksums](hashes.txt)

If Colab cannot open the private GitHub link, download the notebook and upload it directly to Colab. Run all cells in a fresh CPU session. The saved outputs were generated locally. To reproduce with Python 3.12 in an isolated environment:

```bash
python -m pip install -r requirements.txt
python run.py
python plot.py
```

The root CSVs are reference snapshots. New runs write to `results/`. The figure uses the root snapshots when present. The scripts download FDA archives automatically. Do not commit participant-level files.
## Interpretation
results/estimates_YEAR.csv contains unweighted domain n, weighted proportions or differences, standard errors, two-sided 95% pointwise limits and design df. Multiply estimate, se, low and high by 100 for percentages or points. p and holm are supplied for H1-H3 only. Use CSV for full precision. A zero printed by audit.txt is rounding.
* nonfirm includes all offer answers except a definite no. prob_no and affirmative partition that rate. HS and MS use grades 9–12 and 6–8. Bounds vary missing offer answers in the known firm-next-year domain only.
* H1 uses nonfirm as denominator. H2 is the curiosity difference standardized over grade and sex. H2_all_never removes the next-year condition. H3 is offer minus soon within person. Suffix yes limits the outcome to either affirmative answer. yes_switch is discordance in either direction, not longitudinal change.
* table_YEAR.csv is a joint distribution among never-users with both responses. Codes 1 to 4 run from definitely yes to definitely not. Counts under 10 and corresponding shares are blank. Do not reconstruct small cells.
* audit.txt records the analytic flow. validation.txt compares independent formulas and stratified delete-one-PSU jackknife standard errors for H3. Separate runs from an empty input directory produced identical CSV files. Independent calculations use the same FDA source fields.
* 2024 codebook WT_ANALYSIS nonmissing count 29,681 conflicts with 29,861 positive weights observed. Raw SAS weights used without alteration. Check with FDA before publication.
* The files implement Study 1 only. Study 2 is prospective. No clinical screening or student decisions should rely on these estimates.

## Disclosure

Exploratory, unreviewed analysis. OpenAI ChatGPT assisted with design, coding, analysis and writing. This repository presents the survey study only. No institutional endorsement is implied.
