## Model Specifications and Regression Summary

Models include county and year fixed effects and county-clustered standard errors. X denotes the relevant socioeconomic, borrower and loan controls.

```text
Model 1: FinTechShare_ct = beta * Broadband_ct + gamma X_ct + countyFE_c + yearFE_t + error_ct
Model 2: logit[P(Approval_i = 1)] = beta1 FinTech_i + beta2 Group_i
         + beta3 (FinTech_i * Group_i) + gamma X_i + countyFE + yearFE
Model 3: InterestRate_i = beta1 FinTech_i + group terms
         + FinTech-by-group interactions + gamma X_i + countyFE + yearFE + error_i
```

Approval specifications evaluate low-income status and joint low-income/minority status separately. The pricing model allows the FinTech association to differ across borrower groups.

| Selected coefficient | Estimate | Standard error | p-value |
|---|---:|---:|---:|
| Broadband availability → FinTech share | 0.0163 | 0.0031 | < .001 |
| FinTech × low-income, approval logit | −0.0206 | See full regression output | .130 |
| FinTech × joint low-income/minority, approval logit | 0.0936 | See full regression output | < .001 |
| FinTech, pricing reference group (percentage points) | −0.1445 | 0.0056 | < .001 |

This is a selected-coefficient summary, not the complete regression table. [Analysis notebook](Final_Thesis_Code.ipynb) · [HTML notebook export](Final_Thesis_Code.html) · [County-year regression dataset](regression_model1_county_year_2015_2024.csv).

## Key Results at a Glance

**Undergraduate thesis | Wen Zhang | Wenzhou-Kean University**

| Analysis | Sample | Selected finding |
|---|---:|---|
| County-year panel, 2015–2024 | 31,345 | Broadband coefficient 0.0163 (SE 0.0031; p < .001) |
| Approval regressions, 2015–2024 | 3,034,157 | Joint low-income/minority interaction +0.0936 (p < .001), on the log-odds scale |
| Pricing regressions, 2018–2024 | 2,947,442 | Reference-group FinTech rate difference −14.45 basis points |

The cleaned approval sample contains 3,034,177 applications; estimation excludes 20 records. These are observational associations, not causal effects.

### Broadband and FinTech participation

![Broadband and FinTech application share](thesis_broadband.png)

A 10-percentage-point increase in broadband availability corresponds to a 0.163-percentage-point increase in FinTech application share, conditional on controls and fixed effects.

### Approval differences across borrower groups

![Predicted approval probabilities by borrower group](thesis_approval.png)

The low-income interaction is not statistically significant (−0.0206; p = .130). The joint low-income/minority interaction is positive, while the combined FinTech association remains negative. The graph displays model-based predicted probabilities; interaction coefficients themselves are not percentage-point effects.

### Mortgage pricing differences

![FinTech minus non-FinTech mortgage interest rates](thesis_pricing.png)

Conditional point estimates are −14.45 basis points for the reference group, −4.86 for low-income-only borrowers, and −7.70 for minority-only borrowers. Combined subgroup estimates require separate significance tests.

---


# digital-infrastructure-mortgage-access
Research on digital infrastructure, FinTech mortgage lending, and disparities in mortgage access in the United States, 2015–2024.
# Digital Infrastructure and Mortgage Access
## Evidence from FinTech Lending in the United States, 2015–2024

**Wen Zhang**  
Undergraduate Thesis, Economics  
Wenzhou-Kean University

## Overview

This thesis examines how county-level broadband availability and FinTech lending are associated with mortgage access in the United States. It focuses on differences in mortgage applications, approval outcomes, and loan pricing, particularly for low-income and minority borrowers.

The study combines public mortgage, broadband, and demographic data for 2015–2024. It uses county-level panel analysis and loan-level regression models to investigate whether digital financial services are associated with more inclusive access to mortgage credit.

## Research Questions

1. Is greater county-level broadband availability associated with a higher FinTech share of mortgage applications?
2. Does the association between FinTech lending and mortgage approval differ for low-income borrowers and borrowers who are both low-income and minority?
3. How does mortgage pricing differ between FinTech and non-FinTech lenders, and how do these differences vary across borrower groups?

## Data Sources

- **Home Mortgage Disclosure Act (HMDA):** Mortgage applications, lender information, lending decisions, and available loan-pricing characteristics.
- **Federal Communications Commission (FCC):** Broadband availability data aggregated to the county level.
- **American Community Survey (ACS):** County-level socioeconomic and demographic characteristics.

The analysis distinguishes the earlier HMDA reporting framework from the expanded framework introduced in 2018. Pricing analyses use the years and observations for which the relevant variables are available.

## Data Preparation

The workflow includes:

- Standardizing county codes and lender identifiers.
- Harmonizing variable definitions across reporting years.
- Identifying FinTech lenders using a literature-based classification and historical identifier mappings.
- Aggregating and merging mortgage, broadband, and demographic data by county and year.
- Constructing separate analytical samples for mortgage-application shares, approval outcomes, and pricing.

The final cleaned dataset contains **3,034,177 observations**. Individual regression samples vary because of outcome definitions, eligibility restrictions, and missing values.

## Empirical Methods

### Model 1: Broadband Availability and FinTech Lending

County-year panel regressions examine the association between broadband availability and the FinTech share of mortgage applications, incorporating county and year fixed effects and socioeconomic controls.

### Model 2: Mortgage Approval

Loan-level logistic and linear probability models examine the association between FinTech lending and approval outcomes. Interaction terms assess differences for low-income borrowers and borrowers who are both low-income and minority.

### Model 3: Mortgage Pricing

Loan-level ordinary least squares regressions examine interest rates and rate spreads among originated mortgages. Interaction terms assess whether FinTech–non-FinTech pricing differences vary across borrower groups.

## Repository Materials

This repository contains the thesis and supporting materials made available for review, including analysis code, documentation, and selected results.

The thesis provides the full empirical findings, regression-sample definitions, interpretation, and methodological limitations. Supporting scripts and notebooks document the data-processing and analytical workflow.

## Reproducibility

The project uses Python for data preparation, analysis, and visualization.

Large source datasets may need to be obtained separately from the official HMDA, FCC, and ACS sources. The accompanying scripts and documentation specify the inputs, processing steps, and analytical samples used in the study.

Source-data versions, reporting changes, and variable availability should be checked when reproducing the analysis.

## Interpretation and Limitations

The findings describe observational associations and should not be interpreted as causal effects of broadband availability or FinTech lending.

Key limitations include:

- Borrower and lender selection.
- Changes in reporting requirements and variable availability over time.
- Measurement differences across broadband-data sources and years.
- The distinction between county-level broadband availability and individual internet access.
- The restriction of pricing analyses to originated mortgages with available pricing information.

## Data Access and Privacy

The study uses public-use data. Data users should follow the terms and documentation provided by the original publishers.

Credentials, API keys, and other private information are not included in this repository.
