# Statistical Analysis Report
## AI-Driven Emergency Department Triage Decision Support System

**Project:** AI-Driven Emergency Department Triage Decision Support System  
**Dataset:** Emergency Department Triage Dataset (1,267 patient records)  
**Analysis Date:** January 2025  
**Analysis Type:** Advanced Statistical Analysis - Correlation, Hypothesis Testing, Feature Importance

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Methodology](#methodology)
3. [Data Overview](#data-overview)
4. [Correlation Analysis](#correlation-analysis)
5. [Statistical Tests](#statistical-tests)
6. [Feature Importance Analysis](#feature-importance-analysis)
7. [Vital Signs Analysis by Severity](#vital-signs-analysis-by-severity)
8. [Mistriage Analysis](#mistriage-analysis)
9. [Key Findings](#key-findings)
10. [Visualizations](#visualizations)
11. [Complete Analysis Logs](#complete-analysis-logs)
12. [Conclusions and Recommendations](#conclusions-and-recommendations)

---

## Executive Summary

This comprehensive statistical analysis was performed on the Emergency Department Triage dataset to identify key predictors of patient severity (KTAS_expert) and understand relationships between clinical variables. The analysis employed multiple statistical techniques including correlation analysis, chi-square tests, t-tests, ANOVA, and feature importance methods.

### Key Highlights:
- **Dataset Size:** 1,267 patient records with 24 variables
- **Target Variable:** KTAS_expert (Korean Triage and Acuity Scale - Expert Assessment)
- **Strongest Predictor:** KTAS_RN (Nurse-assigned KTAS) with correlation of 0.878
- **Mistriage Rate:** 4.34% of cases
- **Most Significant Categorical Variable:** Mental status (Chi-square: 781.23)

---

## Methodology

### Statistical Techniques Used:

1. **Correlation Analysis**
   - Pearson Correlation: Measures linear relationships between continuous variables
   - Spearman Correlation: Measures monotonic relationships (handles non-linear patterns)

2. **Chi-Square Tests**
   - Tests association between categorical variables and target variable
   - Identifies which categorical features are significantly related to triage severity

3. **Independent T-Tests**
   - Compares means of continuous variables between high-severity (KTAS 1-2) and low-severity (KTAS 4-5) groups
   - Identifies which vital signs differ significantly between severity groups

4. **ANOVA (Analysis of Variance)**
   - Tests if there are significant differences in continuous variables across all KTAS levels (1-5)
   - More comprehensive than t-tests as it considers all severity levels

5. **Feature Importance Analysis**
   - Chi-square feature importance for categorical variables
   - F-test feature importance for all features
   - Ranks features by their predictive power

### Data Preprocessing:
- Handled missing values and special characters (??, #BO!)
- Converted numeric columns to appropriate data types
- Created severity groups for comparative analysis
- Encoded categorical variables for feature importance analysis

---

## Data Overview

**Dataset Characteristics:**
- **Total Records:** 1,267
- **Total Features:** 24
- **Numeric Features Analyzed:** 12
- **Categorical Features Analyzed:** 6

**Key Variables:**
- **Demographics:** Age, Sex, Group
- **Vital Signs:** SBP (Systolic BP), DBP (Diastolic BP), HR (Heart Rate), RR (Respiratory Rate), BT (Body Temperature), Saturation (Oxygen Saturation)
- **Clinical Indicators:** Mental status, Pain, NRS_pain (Numeric Rating Scale), Injury status
- **Operational:** Patients per hour, Arrival mode, Length of stay
- **Target Variables:** KTAS_expert, KTAS_RN, mistriage

---

## Correlation Analysis

### 1.1 Pearson Correlation Matrix (Linear Relationships)

Pearson correlation measures the strength and direction of linear relationships between variables. Values range from -1 (perfect negative correlation) to +1 (perfect positive correlation).

**Key Findings from Pearson Correlation:**

| Feature Pair | Correlation | Interpretation |
|-------------|-------------|---------------|
| KTAS_expert ↔ KTAS_RN | 0.878 | Very strong positive correlation - Nurse and expert assessments highly agree |
| SBP ↔ DBP | 0.769 | Strong positive correlation - Expected physiological relationship |
| Age ↔ KTAS_expert | -0.230 | Moderate negative correlation - Older patients tend to have higher severity |
| RR ↔ KTAS_expert | -0.248 | Moderate negative correlation - Higher respiratory rate associated with higher severity |
| NRS_pain ↔ KTAS_expert | -0.259 | Moderate negative correlation - Higher pain scores associated with higher severity |

**Notable Observations:**
- **KTAS_RN** shows the strongest correlation with the target (0.878), indicating high agreement between nurse and expert assessments
- **Age** shows negative correlation (-0.230), suggesting older patients are more likely to be assigned higher severity levels
- **NRS_pain** and **RR** show negative correlations, meaning higher values are associated with more severe cases (lower KTAS numbers = higher severity)

### 1.2 Spearman Correlation Matrix (Monotonic Relationships)

Spearman correlation captures monotonic relationships (consistently increasing or decreasing) even if not perfectly linear.

**Key Findings from Spearman Correlation:**

| Feature | Pearson | Spearman | Difference | Interpretation |
|---------|---------|----------|------------|----------------|
| Length of stay_min | -0.035 | -0.335 | Large | Non-linear relationship - Spearman captures it better |
| NRS_pain | -0.259 | -0.291 | Moderate | Slight non-linearity present |
| Saturation | 0.174 | 0.119 | Moderate | Relationship may have some non-linear components |

**Insights:**
- **Length of stay** shows a much stronger Spearman correlation (-0.335) than Pearson (-0.035), indicating a non-linear but monotonic relationship with severity
- Most other variables show similar Pearson and Spearman values, suggesting primarily linear relationships

### 1.3 Correlation with Target Variable (KTAS_expert)

**Ranked by Spearman Correlation (Absolute Value):**

| Rank | Feature | Pearson | Spearman | Interpretation |
|------|---------|---------|----------|----------------|
| 1 | KTAS_RN | 0.878 | 0.876 | Excellent predictor - Nurse assessment highly reliable |
| 2 | Length of stay_min | -0.035 | -0.335 | Moderate predictor (non-linear) |
| 3 | NRS_pain | -0.259 | -0.291 | Moderate predictor - Pain is important indicator |
| 4 | Age | -0.230 | -0.229 | Moderate predictor - Age factor in severity |
| 5 | RR | -0.248 | -0.206 | Moderate predictor - Respiratory rate important |
| 6 | Saturation | 0.174 | 0.119 | Weak predictor - Oxygen saturation |
| 7 | Patients per hour | 0.059 | 0.051 | Very weak predictor |
| 8 | SBP | 0.065 | 0.047 | Very weak predictor |
| 9 | HR | 0.035 | 0.047 | Very weak predictor |
| 10 | BT | -0.015 | 0.033 | Negligible predictor |
| 11 | DBP | 0.037 | 0.015 | Negligible predictor |

**Clinical Interpretation:**
- **KTAS_RN** is by far the best predictor, validating the triage system's reliability
- **Pain (NRS_pain)** and **Respiratory Rate** are important clinical indicators
- **Age** plays a significant role in severity assessment
- Vital signs like SBP, DBP, HR show weaker correlations individually but may be important in combination

---

## Statistical Tests

### 2.1 Chi-Square Tests (Categorical Variables vs Target)

Chi-square tests determine if categorical variables are significantly associated with the target variable (KTAS_expert).

**Results Summary:**

| Variable | Chi-square Statistic | p-value | Degrees of Freedom | Significant? | Interpretation |
|----------|---------------------|---------|-------------------|--------------|----------------|
| Mental | 781.23 | < 0.001 | 12 | **Yes** | Extremely strong association - Mental status is critical |
| Arrival mode | 197.08 | < 0.001 | 24 | **Yes** | Strong association - How patient arrives matters |
| Injury | 123.06 | < 0.001 | 4 | **Yes** | Strong association - Injury status important |
| Pain | 107.43 | < 0.001 | 4 | **Yes** | Strong association - Pain presence significant |
| Group | 60.34 | < 0.001 | 4 | **Yes** | Moderate association |
| Sex | 21.10 | 0.0003 | 4 | **Yes** | Weak but significant association |

**Clinical Significance:**
1. **Mental Status** (Chi-square: 781.23) - This is the most significant categorical predictor. Altered mental status is a critical indicator of severity in emergency medicine.
2. **Arrival Mode** (Chi-square: 197.08) - Patients arriving by ambulance or referral may have different severity profiles.
3. **Injury Status** (Chi-square: 123.06) - Whether the visit is injury-related significantly affects triage decisions.
4. **Pain** (Chi-square: 107.43) - Presence of pain is an important clinical indicator.
5. **Sex** (Chi-square: 21.10) - While significant, this is the weakest association, possibly due to different disease presentations by sex.

### 2.2 Independent T-Tests (Continuous Variables by Severity Group)

T-tests compare means between high-severity (KTAS 1-2) and low-severity (KTAS 4-5) groups.

**Results Summary:**

| Variable | T-statistic | p-value | High Severity Mean | Low Severity Mean | Significant? | Clinical Meaning |
|----------|-------------|---------|-------------------|-------------------|-------------|------------------|
| KTAS_RN | -53.12 | < 0.001 | 2.10 | 4.09 | **Yes** | Nurse assessment differs significantly |
| RR | 9.36 | < 0.001 | 20.53 | 19.11 | **Yes** | Higher RR in severe cases |
| Age | 8.72 | < 0.001 | 62.35 | 49.66 | **Yes** | Older patients more severe |
| Saturation | -4.95 | < 0.001 | 96.07 | 97.76 | **Yes** | Lower saturation in severe cases |
| NRS_pain | 3.46 | 0.0006 | 4.19 | 3.68 | **Yes** | Higher pain in severe cases |
| SBP | -2.77 | 0.006 | 128.24 | 134.15 | **Yes** | Lower SBP in severe cases |
| HR | -1.56 | 0.118 | 82.30 | 84.25 | No | Not significantly different |
| Patients/hour | -1.44 | 0.150 | 7.29 | 7.65 | No | Not significantly different |
| DBP | -1.17 | 0.242 | 78.70 | 80.15 | No | Not significantly different |
| Length of stay | 0.99 | 0.324 | 11247.20 | 6219.84 | No | Not significantly different |
| BT | 0.12 | 0.905 | 36.56 | 36.56 | No | Not significantly different |

**Clinical Insights:**
- **Respiratory Rate (RR):** Significantly higher in severe cases (20.53 vs 19.11), indicating respiratory distress
- **Age:** Severe cases are significantly older (62.35 vs 49.66 years), consistent with increased vulnerability
- **Oxygen Saturation:** Lower in severe cases (96.07% vs 97.76%), indicating respiratory compromise
- **Systolic BP:** Lower in severe cases (128.24 vs 134.15), potentially indicating shock or hemodynamic instability
- **Pain Score:** Higher in severe cases (4.19 vs 3.68), though the difference is modest

---

## ANOVA - Analysis of Variance

ANOVA tests for significant differences across all KTAS levels (1-5), providing a more comprehensive view than t-tests.

**Results Summary:**

| Variable | F-statistic | p-value | Significant? | Interpretation |
|----------|-------------|---------|--------------|----------------|
| KTAS_RN | 1069.99 | < 0.001 | **Yes** | Extremely significant across all levels |
| RR | 31.33 | < 0.001 | **Yes** | Significant variation across severity levels |
| NRS_pain | 28.57 | < 0.001 | **Yes** | Pain scores vary significantly by severity |
| Age | 20.13 | < 0.001 | **Yes** | Age distribution differs across severity levels |
| Saturation | 10.58 | < 0.001 | **Yes** | Oxygen saturation varies by severity |
| SBP | 6.99 | < 0.001 | **Yes** | Blood pressure varies by severity |
| DBP | 2.18 | 0.069 | No | Not significantly different |
| Patients/hour | 1.89 | 0.110 | No | Not significantly different |
| HR | 1.29 | 0.272 | No | Not significantly different |
| Length of stay | 1.19 | 0.312 | No | Not significantly different |
| BT | 1.16 | 0.325 | No | Not significantly different |

**Key Findings:**
- **KTAS_RN** shows the highest F-statistic (1069.99), confirming it's an excellent discriminator across all severity levels
- **Respiratory Rate** and **Pain Score** are strong discriminators across severity levels
- **Age** shows significant variation, with severity increasing with age
- **Vital signs** (SBP, Saturation) show significant but weaker discrimination
- **Body Temperature** and **Heart Rate** do not significantly differ across severity levels

---

## Feature Importance Analysis

### 4.1 Chi-Square Feature Importance (Categorical Variables)

Ranks categorical features by their association strength with the target variable.

**Ranking:**

| Rank | Feature | Chi2 Score | p-value | Interpretation |
|------|---------|------------|---------|----------------|
| 1 | Mental | 1046.54 | < 0.001 | Most important categorical feature |
| 2 | Injury | 99.36 | < 0.001 | Second most important |
| 3 | Pain | 46.89 | < 0.001 | Third most important |
| 4 | Group | 32.77 | < 0.001 | Moderate importance |
| 5 | Sex | 10.09 | 0.039 | Weak but significant |
| 6 | Arrival mode | 1.99 | 0.737 | Not significant |

**Clinical Relevance:**
- **Mental Status** is overwhelmingly the most important categorical predictor (1046.54 vs next highest 99.36)
- **Injury Status** and **Pain** are also highly important
- **Arrival Mode** shows low importance in this analysis, contrary to chi-square test results (may be due to encoding method)

### 4.2 F-Test Feature Importance (All Features)

Ranks all features (numeric and categorical) by their F-statistic values.

**Top 10 Features:**

| Rank | Feature | F-Score | p-value | Type | Interpretation |
|------|---------|---------|---------|------|----------------|
| 1 | KTAS_RN | 1069.99 | < 0.001 | Numeric | Best overall predictor |
| 2 | Mental | 243.96 | < 0.001 | Categorical | Most important clinical indicator |
| 3 | Injury | 33.94 | < 0.001 | Categorical | Important clinical indicator |
| 4 | Pain | 29.23 | < 0.001 | Categorical | Important clinical indicator |
| 5 | RR | 23.93 | < 0.001 | Numeric | Important vital sign |
| 6 | NRS_pain | 22.49 | < 0.001 | Numeric | Pain quantification important |
| 7 | Age | 20.13 | < 0.001 | Numeric | Demographic factor |
| 8 | Group | 15.78 | < 0.001 | Categorical | Moderate importance |
| 9 | Saturation | 8.87 | < 0.001 | Numeric | Vital sign |
| 10 | Sex | 5.34 | 0.0003 | Categorical | Weak but significant |

**Model Development Insights:**
For machine learning model development, prioritize:
1. **KTAS_RN** - Include as feature (if available) or use as validation
2. **Mental Status** - Critical feature to include
3. **Injury, Pain, NRS_pain** - High priority features
4. **RR, Age** - Important numeric features
5. **Saturation** - Include as vital sign feature

---

## Vital Signs Analysis by Severity

### Statistical Summary by KTAS Level

**Systolic Blood Pressure (SBP):**
- KTAS 1 (Resuscitation): Mean 97.83 mmHg (SD: 41.85) - Highly variable, often low
- KTAS 2 (Emergency): Mean 129.95 mmHg (SD: 30.86)
- KTAS 3 (Urgent): Mean 135.62 mmHg (SD: 27.73)
- KTAS 4-5 (Less/Non-urgent): Mean ~134 mmHg
- **Pattern:** Lower SBP in most severe cases, stabilizing in moderate cases

**Diastolic Blood Pressure (DBP):**
- Relatively stable across severity levels (~79-80 mmHg)
- KTAS 1 shows lower mean (66.10) but high variability
- **Pattern:** Less discriminatory than SBP

**Heart Rate (HR):**
- Relatively stable across all severity levels (~81-88 bpm)
- **Pattern:** Not a strong discriminator of severity

**Respiratory Rate (RR):**
- KTAS 1: Mean 24.20/min (SD: 3.71) - Elevated
- KTAS 2: Mean 20.36/min (SD: 2.33)
- KTAS 3-5: Mean ~19/min
- **Pattern:** Higher RR in severe cases, significant discriminator

**Body Temperature (BT):**
- Very stable across all severity levels (~36.5-36.6°C)
- **Pattern:** Not a discriminator of severity in this dataset

**Oxygen Saturation:**
- KTAS 1: Mean 88.38% (SD: 10.65) - Significantly lower
- KTAS 2: Mean 96.49% (SD: 3.75)
- KTAS 3-5: Mean ~97-98%
- **Pattern:** Critical discriminator - low saturation indicates severe cases

**Clinical Interpretation:**
- **Oxygen Saturation** and **Respiratory Rate** are the most important vital signs for severity assessment
- **Systolic BP** shows some discriminatory power, especially in critical cases
- **Heart Rate** and **Body Temperature** are less useful for severity discrimination
- Vital signs should be interpreted in combination, not isolation

---

## Mistriage Analysis

### Mistriage Rate
**Overall Mistriage Rate: 4.34%** (55 out of 1,267 cases)

This is a relatively low rate, indicating good agreement between nurse assessments and expert assessments in most cases.

### Factors Associated with Mistriage

**Significant Factors:**

| Variable | Correct Mean | Mistriage Mean | p-value | Interpretation |
|----------|--------------|----------------|---------|----------------|
| KTAS_RN | 3.31 | 2.75 | < 0.001 | Mistriage cases have lower nurse-assigned severity |
| HR | 83.57 | 90.22 | 0.003 | Mistriage cases have higher heart rate |

**Non-Significant Factors:**
- Age, Length of stay, Saturation, DBP, Patients/hour, RR, NRS_pain, SBP, BT

**Clinical Insights:**
1. **KTAS_RN Difference:** When mistriage occurs, nurses tend to assign lower severity (mean 2.75) than experts, suggesting potential under-triage
2. **Heart Rate:** Mistriage cases show elevated heart rate (90.22 vs 83.57), which might be a subtle indicator that was missed
3. **Other Vital Signs:** No significant differences in other vital signs, suggesting mistriage may be due to:
   - Complex clinical presentations
   - Subtle signs not captured by vital signs alone
   - Clinical judgment factors beyond measured variables

**Recommendations:**
- Focus training on cases with elevated HR but otherwise normal vitals
- Review cases where nurse assigned lower severity than expert
- Consider HR as an additional factor in borderline cases

---

## Key Findings

### 1. Predictor Rankings

**Best Predictors (in order):**
1. **KTAS_RN** (0.878 correlation) - Nurse assessment is highly reliable
2. **Mental Status** (Chi-square: 781.23) - Most important clinical indicator
3. **NRS_pain** (-0.291 correlation) - Pain quantification important
4. **Respiratory Rate** (-0.248 correlation) - Critical vital sign
5. **Age** (-0.230 correlation) - Demographic factor

### 2. Vital Signs Importance

**Most Discriminatory Vital Signs:**
1. **Oxygen Saturation** - Critical for severe cases (mean 88% in KTAS 1)
2. **Respiratory Rate** - Significantly higher in severe cases
3. **Systolic BP** - Lower in severe cases, especially critical ones

**Less Discriminatory Vital Signs:**
- Heart Rate - Relatively stable across severity levels
- Body Temperature - Very stable, not discriminatory
- Diastolic BP - Less variable than SBP

### 3. Categorical Variables

**Most Important:**
- **Mental Status** - Overwhelmingly the most important (1046.54 Chi2 score)
- **Injury Status** - Strong association
- **Pain** - Important clinical indicator

### 4. Mistriage Patterns

- Low overall rate (4.34%) indicates good system performance
- Under-triage tendency (nurses assign lower severity)
- Elevated HR may be a subtle indicator in mistriage cases

---

## Visualizations

The following visualization files have been generated:

1. **correlation_matrices.png** (467KB)
   - Pearson and Spearman correlation heatmaps
   - Shows relationships between all numeric variables
   - Color-coded for easy interpretation

2. **target_correlations.png** (175KB)
   - Bar chart showing correlation of each feature with KTAS_expert
   - Compares Pearson vs Spearman correlations
   - Identifies strongest predictors

3. **chi2_tests.png** (99KB)
   - Bar chart of chi-square test results
   - Shows significance of categorical variables
   - Highlights most important categorical predictors

4. **anova_results.png** (178KB)
   - F-statistics and p-values for ANOVA tests
   - Shows which variables differ significantly across severity levels
   - Two-panel visualization for comprehensive view

5. **feature_importance.png** (150KB)
   - Top 10 features by Chi-square and F-test
   - Side-by-side comparison
   - Identifies most important features for modeling

6. **vital_signs_by_severity.png** (376KB)
   - Box plots of vital signs across KTAS levels
   - Shows distributions and outliers
   - Helps identify patterns in vital signs by severity

---

## Complete Analysis Logs

```
Loading data...
Successfully loaded with latin-1 encoding
Data loaded: 1267 rows, 24 columns

Preprocessing data...
================================================================================
ADVANCED STATISTICAL ANALYSIS
================================================================================

1. CORRELATION ANALYSIS
--------------------------------------------------------------------------------

1.1 Pearson Correlation Matrix (Linear Relationships)
                            Age  Patients number per hour  ...  KTAS_expert  KTAS_RN
Age                       1.000                     0.019  ...       -0.230   -0.208
Patients number per hour  0.019                     1.000  ...        0.059    0.066
SBP                       0.071                    -0.014  ...        0.065    0.038
DBP                      -0.006                    -0.013  ...        0.037    0.008
HR                       -0.094                    -0.024  ...        0.035    0.025
RR                        0.100                     0.065  ...       -0.248   -0.210
BT                       -0.053                     0.021  ...       -0.015    0.016
Saturation               -0.176                    -0.006  ...        0.174    0.153
NRS_pain                  0.010                    -0.020  ...       -0.259   -0.189
Length of stay_min       -0.010                     0.048  ...       -0.035   -0.020
KTAS_expert              -0.230                     0.059  ...        1.000    0.878
KTAS_RN                  -0.208                     0.066  ...        0.878    1.000

[12 rows x 12 columns]

1.2 Spearman Correlation Matrix (Monotonic Relationships)
                            Age  Patients number per hour  ...  KTAS_expert  KTAS_RN
Age                       1.000                     0.022  ...       -0.229   -0.206
Patients number per hour  0.022                     1.000  ...        0.051    0.057
SBP                       0.071                    -0.020  ...        0.047    0.016
DBP                      -0.005                    -0.013  ...        0.015   -0.010
HR                       -0.094                    -0.030  ...        0.047    0.035
RR                        0.104                     0.078  ...       -0.206   -0.174
BT                       -0.047                     0.005  ...        0.033    0.038
Saturation               -0.275                    -0.026  ...        0.119    0.124
NRS_pain                  0.003                    -0.011  ...       -0.291   -0.210
Length of stay_min        0.241                    -0.049  ...       -0.335   -0.289
KTAS_expert              -0.229                     0.051  ...        1.000    0.876
KTAS_RN                  -0.206                     0.057  ...        0.876    1.000

[12 rows x 12 columns]

✓ Saved: correlation_matrices.png

1.3 Correlation with Target Variable (KTAS_expert)
                          Pearson  Spearman
KTAS_expert                 1.000     1.000
KTAS_RN                     0.878     0.876
Length of stay_min         -0.035    -0.335
NRS_pain                   -0.259    -0.291
Age                        -0.230    -0.229
RR                         -0.248    -0.206
Saturation                  0.174     0.119
Patients number per hour    0.059     0.051
SBP                         0.065     0.047
HR                          0.035     0.047
BT                         -0.015     0.033
DBP                         0.037     0.015
✓ Saved: target_correlations.png


2. STATISTICAL TESTS
--------------------------------------------------------------------------------

2.1 Chi-Square Tests (Categorical Variables vs Target)
    Variable  Chi-square       p-value  Degrees of Freedom Significant
         Sex   21.095804  3.031151e-04                   4         Yes
Arrival mode  197.081098  3.835221e-29                  24         Yes
      Injury  123.056800  1.187497e-25                   4         Yes
      Mental  781.227764 1.752606e-159                  12         Yes
        Pain  107.433002  2.566482e-22                   4         Yes
       Group   60.342162  2.458204e-12                   4         Yes

✓ Saved: chi2_tests.png

2.2 Independent T-Tests (Continuous Variables by KTAS Level)
                Variable  T-statistic       p-value    High Mean    Low Mean Significant
                 KTAS_RN   -53.124902 4.857798e-261     2.097561    4.093633         Yes
                      RR     9.355293  9.259795e-20    20.526316   19.109434         Yes
                     Age     8.719441  1.676183e-17    62.349593   49.664794         Yes
              Saturation    -4.954869  1.126466e-06    96.070968   97.763819         Yes
                NRS_pain     3.455722  5.974373e-04     4.192661    3.679144         Yes
                     SBP    -2.771583  5.715939e-03   128.243363  134.145283         Yes
                      HR    -1.563628  1.183223e-01    82.300000   84.250943          No
Patients number per hour    -1.440551  1.501138e-01     7.292683    7.647940          No
                     DBP    -1.171717  2.416830e-01    78.702703   80.149057          No
      Length of stay_min     0.987129  3.238865e-01 11247.203252 6219.844569          No
                      BT     0.119466  9.049377e-01    36.564655   36.559434          No


3. ANOVA - Analysis of Variance
--------------------------------------------------------------------------------
                Variable  F-statistic      p-value Significant
                 KTAS_RN  1069.996331 0.000000e+00         Yes
                      RR    31.329679 6.903620e-25         Yes
                NRS_pain    28.566367 5.042252e-22         Yes
                     Age    20.130510 4.358967e-16         Yes
              Saturation    10.575574 2.866165e-08         Yes
                     SBP     6.996078 1.438150e-05         Yes
                     DBP     2.184685 6.863236e-02          No
Patients number per hour     1.888131 1.101334e-01          No
                      HR     1.288545 2.724802e-01          No
      Length of stay_min     1.192338 3.123661e-01          No
                      BT     1.164586 3.247462e-01          No

✓ Saved: anova_results.png


4. FEATURE IMPORTANCE ANALYSIS
--------------------------------------------------------------------------------

4.1 Chi-Square Feature Importance (Categorical)
     Feature  Chi2_Score       P-value
      Mental 1046.541314 2.924131e-225
      Injury   99.358411  1.347178e-20
        Pain   46.890647  1.607019e-09
       Group   32.766699  1.333322e-06
         Sex   10.090021  3.893828e-02
Arrival mode    1.995512  7.365844e-01

4.2 F-Test Feature Importance (All Features)
   Feature     F_Score       P-value
   KTAS_RN 1069.996331  0.000000e+00
    Mental  243.955569 2.948858e-155
    Injury   33.939116  6.245373e-27
      Pain   29.230836  2.851462e-23
        RR   23.928339  4.211113e-19
  NRS_pain   22.486219  5.842585e-18
       Age   20.130510  4.358967e-16
     Group   15.777424  1.317155e-12
Saturation    8.873898  4.572884e-07
       Sex    5.342085  2.882067e-04

✓ Saved: feature_importance.png


5. VITAL SIGNS ANALYSIS BY SEVERITY LEVEL
--------------------------------------------------------------------------------
Vital Sign  KTAS Level       Mean       Std  Median  Min   Max  Count
       SBP           1  97.833333 41.854365   89.50 50.0 160.0     12
       SBP           2 129.948598 30.863811  130.00 60.0 275.0    214
       SBP           3 135.621399 27.729263  130.50 86.0 233.0    486
       SBP           4 134.299127 24.036352  130.00 90.0 220.0    458
       SBP           5 133.166667 24.811969  130.00 90.0 199.0     72
       DBP           1  66.100000 26.375283   67.50 33.0 100.0     10
       DBP           2  79.297170 17.653897   80.00 31.0 154.0    212
       DBP           3  79.870370 14.709758   80.00 44.0 136.0    486
       DBP           4  80.174672 14.106195   80.00 36.0 160.0    458
       DBP           5  79.986111 14.132664   78.50 53.0 130.0     72
        HR           1  87.642857 26.971800   98.00 37.0 122.0     14
        HR           2  81.953704 18.923535   80.00 32.0 140.0    216
        HR           3  84.435318 17.865277   82.00 42.0 148.0    487
        HR           4  84.000000 13.995623   81.00 50.0 126.0    458
        HR           5  85.847222 13.357131   86.00 58.0 117.0     72
        RR           1  24.200000  3.705851   24.00 20.0  30.0     10
        RR           2  20.357798  2.328042   20.00 16.0  30.0    218
        RR           3  19.462012  2.014887   20.00 14.0  30.0    487
        RR           4  19.131004  1.583655   20.00 16.0  24.0    458
        RR           5  18.972222  1.574195   20.00 16.0  22.0     72
        BT           1  36.378571  0.556332   36.15 35.7  37.4     14
        BT           2  36.576606  0.725096   36.40 35.9  41.0    218
        BT           3  36.611294  0.530253   36.50 35.0  39.5    487
        BT           4  36.565284  0.470248   36.50 35.5  39.3    458
        BT           5  36.522222  0.451046   36.50 36.0  38.4     72
Saturation           1  88.375000 10.649447   92.00 68.0  99.0      8
Saturation           2  96.489796  3.749644   98.00 74.0 100.0    147
Saturation           3  97.027778  5.681399   98.00 20.0 100.0    216
Saturation           4  97.784530  1.112047   98.00 93.0 100.0    181
Saturation           5  97.555556  0.783823   98.00 96.0  99.0     18

✓ Saved: vital_signs_by_severity.png


6. MISTRIAGE STATISTICAL ANALYSIS
--------------------------------------------------------------------------------

Mistriage Rate: 4.34%

Factors Associated with Mistriage:
                Variable  Correct Mean  Mistriage Mean  P-value Significant
                 KTAS_RN      3.308048        2.745455 0.000003         Yes
                      HR     83.571295       90.218182 0.003285         Yes
                     Age     54.256244       51.545455 0.317943          No
      Length of stay_min  11289.680851     1070.018182 0.354699          No
              Saturation     97.029474       97.695652 0.469599          No
                     DBP     79.949953       81.345455 0.500807          No
Patients number per hour      7.547641        7.290909 0.557082          No
                      RR     19.458647       19.309091 0.587600          No
                NRS_pain      4.037891        3.909091 0.602020          No
                     SBP    134.263653      133.018182 0.737305          No
                      BT     36.566324       36.563636 0.970172          No


7. STRONG CORRELATION PAIRS
--------------------------------------------------------------------------------
 Variable 1 Variable 2  Correlation
KTAS_expert    KTAS_RN     0.878191
        SBP        DBP     0.769193


================================================================================
STATISTICAL ANALYSIS SUMMARY
================================================================================

✓ Correlation Analysis: Completed
  - Pearson and Spearman correlation matrices generated
  - Feature correlations with target variable analyzed

✓ Statistical Tests: Completed
  - Chi-square tests for categorical variables
  - T-tests for continuous variables
  - ANOVA for variance analysis

✓ Feature Importance: Completed
  - Chi-square and F-test feature importance calculated

✓ Visualizations: Generated
  - correlation_matrices.png
  - target_correlations.png
  - chi2_tests.png
  - anova_results.png
  - feature_importance.png
  - vital_signs_by_severity.png

================================================================================
Analysis Complete!
================================================================================
```

---

## Conclusions and Recommendations

### Conclusions

1. **Nurse Assessment Reliability:** The high correlation (0.878) between KTAS_RN and KTAS_expert validates the triage system's reliability and suggests nurse assessments are generally accurate.

2. **Critical Predictors Identified:**
   - **Mental Status** is the most important clinical indicator (Chi-square: 781.23)
   - **Pain assessment** (both presence and NRS score) is highly significant
   - **Respiratory parameters** (RR and Saturation) are critical vital signs
   - **Age** is an important demographic factor

3. **Vital Signs Hierarchy:**
   - **Oxygen Saturation** and **Respiratory Rate** are the most discriminatory vital signs
   - **Systolic BP** shows some discriminatory power
   - **Heart Rate** and **Body Temperature** are less useful for severity discrimination

4. **Mistriage Analysis:**
   - Low mistriage rate (4.34%) indicates good system performance
   - Under-triage tendency suggests need for training on borderline cases
   - Elevated HR may be a subtle indicator in mistriage cases

### Recommendations for Model Development

1. **Feature Selection Priority:**
   - **Must Include:** Mental Status, Pain (presence and NRS), Injury Status, RR, Saturation, Age
   - **Should Include:** SBP, Group, Sex
   - **Optional:** HR, BT, DBP (lower priority based on analysis)

2. **Model Architecture:**
   - Use ensemble methods (Random Forest, XGBoost) that can handle mixed data types
   - Consider feature interactions, especially between Mental Status and vital signs
   - Implement feature importance-based feature selection

3. **Clinical Integration:**
   - Emphasize Mental Status assessment in triage protocols
   - Highlight Respiratory Rate and Oxygen Saturation as critical vital signs
   - Consider age-adjusted thresholds for severity assessment

4. **Quality Improvement:**
   - Focus training on cases with elevated HR but otherwise normal vitals
   - Review under-triage cases to identify patterns
   - Consider HR as additional factor in borderline severity assessments

### Limitations

1. **Dataset Size:** 1,267 records is moderate but may limit generalizability
2. **Missing Data:** Some vital signs have missing values that were handled but may affect results
3. **Temporal Factors:** Analysis doesn't account for time-of-day or seasonal variations
4. **Clinical Context:** Some clinical nuances may not be captured in structured data

### Future Work

1. **Advanced Modeling:** Develop ML models using identified important features
2. **Feature Engineering:** Create interaction features (e.g., Age × Mental Status)
3. **Validation:** Cross-validate findings on independent dataset
4. **Real-time Integration:** Implement findings in decision support system

---

## Appendix: Technical Details

### Software and Libraries Used:
- Python 3.13
- pandas 2.3.3
- numpy 2.4.0
- scipy 1.16.3
- scikit-learn 1.8.0
- matplotlib 3.10.8
- seaborn 0.13.2

### Statistical Significance Threshold:
- p-value < 0.05 considered statistically significant
- Bonferroni correction could be applied for multiple comparisons in future work

### Data Encoding:
- CSV file encoded as Latin-1 (ISO-8859-1)
- Missing values handled with appropriate imputation strategies

---

**Report Generated:** January 2025  
**Analysis Script:** statistical_analysis.py  
**Dataset:** data.csv (1,267 records, 24 variables)

