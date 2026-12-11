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
