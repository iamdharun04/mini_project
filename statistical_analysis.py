"""
Advanced Statistical Analysis for ED Triage Decision Support System
This script performs correlation analysis, statistical tests, and advanced visualizations
that complement the EDA document.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import chi2_contingency, ttest_ind, f_oneway, pearsonr, spearmanr
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_selection import chi2, f_classif
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

# Load data
print("Loading data...")
df = pd.read_csv('data.csv', sep=';', encoding='utf-8')
print(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns\n")

# Data preprocessing
print("Preprocessing data...")
# Handle missing values and special characters
df = df.replace(['??', '??', '#BO!', '??'], np.nan)
df = df.replace('', np.nan)

# Convert numeric columns
numeric_cols = ['Age', 'Patients number per hour', 'SBP', 'DBP', 'HR', 'RR', 'BT', 
                'Saturation', 'NRS_pain', 'Length of stay_min', 'KTAS duration_min']
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Create a copy for analysis
df_clean = df.copy()

print("="*80)
print("ADVANCED STATISTICAL ANALYSIS")
print("="*80)

# ============================================================================
# 1. CORRELATION ANALYSIS
# ============================================================================
print("\n1. CORRELATION ANALYSIS")
print("-"*80)

# Select numeric features for correlation
numeric_features = ['Age', 'Patients number per hour', 'SBP', 'DBP', 'HR', 'RR', 
                   'BT', 'Saturation', 'NRS_pain', 'Length of stay_min', 
                   'KTAS_expert', 'KTAS_RN']

# Filter to existing columns
numeric_features = [col for col in numeric_features if col in df_clean.columns]

# Calculate correlation matrices
print("\n1.1 Pearson Correlation Matrix (Linear Relationships)")
corr_pearson = df_clean[numeric_features].corr(method='pearson')
print(corr_pearson.round(3))

print("\n1.2 Spearman Correlation Matrix (Monotonic Relationships)")
corr_spearman = df_clean[numeric_features].corr(method='spearman')
print(corr_spearman.round(3))

# Visualize correlation matrices
fig, axes = plt.subplots(1, 2, figsize=(20, 8))

# Pearson correlation heatmap
mask = np.triu(np.ones_like(corr_pearson, dtype=bool))
sns.heatmap(corr_pearson, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=axes[0])
axes[0].set_title('Pearson Correlation Matrix (Linear Relationships)', fontsize=14, fontweight='bold')
axes[0].tick_params(axis='both', labelsize=9)

# Spearman correlation heatmap
mask = np.triu(np.ones_like(corr_spearman, dtype=bool))
sns.heatmap(corr_spearman, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=axes[1])
axes[1].set_title('Spearman Correlation Matrix (Monotonic Relationships)', fontsize=14, fontweight='bold')
axes[1].tick_params(axis='both', labelsize=9)

plt.tight_layout()
plt.savefig('correlation_matrices.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: correlation_matrices.png")
plt.close()

# Correlation with target variable (KTAS_expert)
print("\n1.3 Correlation with Target Variable (KTAS_expert)")
target_corr = pd.DataFrame({
    'Pearson': df_clean[numeric_features].corrwith(df_clean['KTAS_expert'], method='pearson'),
    'Spearman': df_clean[numeric_features].corrwith(df_clean['KTAS_expert'], method='spearman')
})
target_corr = target_corr.sort_values('Spearman', key=abs, ascending=False)
print(target_corr.round(3))

# Visualize target correlations
fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(target_corr))
width = 0.35
ax.bar(x - width/2, target_corr['Pearson'], width, label='Pearson', alpha=0.8)
ax.bar(x + width/2, target_corr['Spearman'], width, label='Spearman', alpha=0.8)
ax.set_xlabel('Features', fontweight='bold')
ax.set_ylabel('Correlation Coefficient', fontweight='bold')
ax.set_title('Feature Correlations with KTAS_expert (Target Variable)', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(target_corr.index, rotation=45, ha='right')
ax.legend()
ax.grid(axis='y', alpha=0.3)
ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
plt.tight_layout()
plt.savefig('target_correlations.png', dpi=300, bbox_inches='tight')
print("✓ Saved: target_correlations.png")
plt.close()

# ============================================================================
# 2. STATISTICAL TESTS
# ============================================================================
print("\n\n2. STATISTICAL TESTS")
print("-"*80)

# 2.1 Chi-square tests for categorical variables
print("\n2.1 Chi-Square Tests (Categorical Variables vs Target)")

categorical_vars = ['Sex', 'Arrival mode', 'Injury', 'Mental', 'Pain', 'Group']
chi2_results = []

for var in categorical_vars:
    if var in df_clean.columns:
        # Create contingency table
        contingency = pd.crosstab(df_clean[var], df_clean['KTAS_expert'])
        chi2_stat, p_value, dof, expected = chi2_contingency(contingency)
        
        chi2_results.append({
            'Variable': var,
            'Chi-square': chi2_stat,
            'p-value': p_value,
            'Degrees of Freedom': dof,
            'Significant': 'Yes' if p_value < 0.05 else 'No'
        })

chi2_df = pd.DataFrame(chi2_results)
print(chi2_df.to_string(index=False))

# Visualize chi-square results
fig, ax = plt.subplots(figsize=(10, 6))
colors = ['red' if p < 0.05 else 'gray' for p in chi2_df['p-value']]
ax.barh(chi2_df['Variable'], -np.log10(chi2_df['p-value']), color=colors, alpha=0.7)
ax.axvline(x=-np.log10(0.05), color='red', linestyle='--', label='p=0.05 threshold')
ax.set_xlabel('-log10(p-value)', fontweight='bold')
ax.set_ylabel('Variables', fontweight='bold')
ax.set_title('Chi-Square Test Results: Association with KTAS_expert', fontsize=14, fontweight='bold')
ax.legend()
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('chi2_tests.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: chi2_tests.png")
plt.close()

# 2.2 T-tests for continuous variables by target groups
print("\n2.2 Independent T-Tests (Continuous Variables by KTAS Level)")

# Group by high severity (KTAS 1-2) vs low severity (KTAS 4-5)
df_clean['Severity_Group'] = df_clean['KTAS_expert'].apply(
    lambda x: 'High (1-2)' if x in [1, 2] else 'Low (4-5)' if x in [4, 5] else 'Medium (3)'
)

t_test_results = []
for var in numeric_features:
    if var != 'KTAS_expert':
        high_severity = df_clean[df_clean['Severity_Group'] == 'High (1-2)'][var].dropna()
        low_severity = df_clean[df_clean['Severity_Group'] == 'Low (4-5)'][var].dropna()
        
        if len(high_severity) > 1 and len(low_severity) > 1:
            t_stat, p_value = ttest_ind(high_severity, low_severity)
            t_test_results.append({
                'Variable': var,
                'T-statistic': t_stat,
                'p-value': p_value,
                'High Mean': high_severity.mean(),
                'Low Mean': low_severity.mean(),
                'Significant': 'Yes' if p_value < 0.05 else 'No'
            })

t_test_df = pd.DataFrame(t_test_results)
t_test_df = t_test_df.sort_values('p-value')
print(t_test_df.to_string(index=False))

# ============================================================================
# 3. ANOVA - Analysis of Variance
# ============================================================================
print("\n\n3. ANOVA - Analysis of Variance")
print("-"*80)

anova_results = []
for var in numeric_features:
    if var != 'KTAS_expert':
        groups = [group[var].dropna().values 
                 for name, group in df_clean.groupby('KTAS_expert') 
                 if len(group[var].dropna()) > 0]
        
        if len(groups) >= 2:
            f_stat, p_value = f_oneway(*groups)
            anova_results.append({
                'Variable': var,
                'F-statistic': f_stat,
                'p-value': p_value,
                'Significant': 'Yes' if p_value < 0.05 else 'No'
            })

anova_df = pd.DataFrame(anova_results)
anova_df = anova_df.sort_values('p-value')
print(anova_df.to_string(index=False))

# Visualize ANOVA results
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# F-statistics
colors = ['red' if p < 0.05 else 'gray' for p in anova_df['p-value']]
ax1.barh(anova_df['Variable'], anova_df['F-statistic'], color=colors, alpha=0.7)
ax1.set_xlabel('F-statistic', fontweight='bold')
ax1.set_ylabel('Variables', fontweight='bold')
ax1.set_title('ANOVA F-Statistics by Variable', fontsize=14, fontweight='bold')
ax1.grid(axis='x', alpha=0.3)

# P-values
ax2.barh(anova_df['Variable'], -np.log10(anova_df['p-value']), color=colors, alpha=0.7)
ax2.axvline(x=-np.log10(0.05), color='red', linestyle='--', label='p=0.05 threshold')
ax2.set_xlabel('-log10(p-value)', fontweight='bold')
ax2.set_ylabel('Variables', fontweight='bold')
ax2.set_title('ANOVA P-Values (Significance)', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('anova_results.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: anova_results.png")
plt.close()

# ============================================================================
# 4. FEATURE IMPORTANCE ANALYSIS
# ============================================================================
print("\n\n4. FEATURE IMPORTANCE ANALYSIS")
print("-"*80)

# Prepare data for feature importance
df_features = df_clean.copy()

# Encode categorical variables
le_dict = {}
categorical_for_importance = ['Sex', 'Arrival mode', 'Injury', 'Mental', 'Pain', 'Group']
for col in categorical_for_importance:
    if col in df_features.columns:
        le = LabelEncoder()
        df_features[col] = le.fit_transform(df_features[col].astype(str))
        le_dict[col] = le

# Select features
feature_cols = numeric_features + categorical_for_importance
feature_cols = [col for col in feature_cols if col in df_features.columns and col != 'KTAS_expert']

X = df_features[feature_cols].fillna(df_features[feature_cols].median())
y = df_features['KTAS_expert'].fillna(df_features['KTAS_expert'].median())

# Chi-square for categorical features
chi2_scores, chi2_pvalues = chi2(X[categorical_for_importance], y)
chi2_importance = pd.DataFrame({
    'Feature': categorical_for_importance,
    'Chi2_Score': chi2_scores,
    'P-value': chi2_pvalues
}).sort_values('Chi2_Score', ascending=False)

# F-test for all features
f_scores, f_pvalues = f_classif(X, y)
f_importance = pd.DataFrame({
    'Feature': feature_cols,
    'F_Score': f_scores,
    'P-value': f_pvalues
}).sort_values('F_Score', ascending=False)

print("\n4.1 Chi-Square Feature Importance (Categorical)")
print(chi2_importance.to_string(index=False))

print("\n4.2 F-Test Feature Importance (All Features)")
print(f_importance.head(10).to_string(index=False))

# Visualize feature importance
fig, axes = plt.subplots(1, 2, figsize=(16, 8))

# Chi-square importance
top_chi2 = chi2_importance.head(10)
axes[0].barh(top_chi2['Feature'], top_chi2['Chi2_Score'], color='steelblue', alpha=0.7)
axes[0].set_xlabel('Chi-Square Score', fontweight='bold')
axes[0].set_ylabel('Features', fontweight='bold')
axes[0].set_title('Top 10 Features by Chi-Square Score', fontsize=14, fontweight='bold')
axes[0].grid(axis='x', alpha=0.3)

# F-test importance
top_f = f_importance.head(10)
axes[1].barh(top_f['Feature'], top_f['F_Score'], color='coral', alpha=0.7)
axes[1].set_xlabel('F-Score', fontweight='bold')
axes[1].set_ylabel('Features', fontweight='bold')
axes[1].set_title('Top 10 Features by F-Score', fontsize=14, fontweight='bold')
axes[1].grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: feature_importance.png")
plt.close()

# ============================================================================
# 5. VITAL SIGNS ANALYSIS BY SEVERITY
# ============================================================================
print("\n\n5. VITAL SIGNS ANALYSIS BY SEVERITY LEVEL")
print("-"*80)

vital_signs = ['SBP', 'DBP', 'HR', 'RR', 'BT', 'Saturation']
vital_signs = [v for v in vital_signs if v in df_clean.columns]

# Statistical summary by KTAS level
vital_summary = []
for vital in vital_signs:
    for ktas in sorted(df_clean['KTAS_expert'].dropna().unique()):
        data = df_clean[df_clean['KTAS_expert'] == ktas][vital].dropna()
        if len(data) > 0:
            vital_summary.append({
                'Vital Sign': vital,
                'KTAS Level': int(ktas),
                'Mean': data.mean(),
                'Std': data.std(),
                'Median': data.median(),
                'Min': data.min(),
                'Max': data.max(),
                'Count': len(data)
            })

vital_summary_df = pd.DataFrame(vital_summary)
print(vital_summary_df.to_string(index=False))

# Visualize vital signs by KTAS level
n_vitals = len(vital_signs)
n_cols = 3
n_rows = (n_vitals + n_cols - 1) // n_cols

fig, axes = plt.subplots(n_rows, n_cols, figsize=(18, 6*n_rows))
axes = axes.flatten() if n_vitals > 1 else [axes]

for idx, vital in enumerate(vital_signs):
    ax = axes[idx]
    data_by_ktas = [df_clean[df_clean['KTAS_expert'] == ktas][vital].dropna().values 
                    for ktas in sorted(df_clean['KTAS_expert'].dropna().unique())]
    
    bp = ax.boxplot(data_by_ktas, labels=sorted(df_clean['KTAS_expert'].dropna().unique()),
                    patch_artist=True, showmeans=True)
    
    # Color boxes
    colors_box = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    for patch, color in zip(bp['boxes'], colors_box[:len(bp['boxes'])]):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    ax.set_xlabel('KTAS Level', fontweight='bold')
    ax.set_ylabel(vital, fontweight='bold')
    ax.set_title(f'{vital} Distribution by KTAS Level', fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

# Hide extra subplots
for idx in range(n_vitals, len(axes)):
    axes[idx].axis('off')

plt.tight_layout()
plt.savefig('vital_signs_by_severity.png', dpi=300, bbox_inches='tight')
print("\n✓ Saved: vital_signs_by_severity.png")
plt.close()

# ============================================================================
# 6. MISTRIAGE ANALYSIS - STATISTICAL PERSPECTIVE
# ============================================================================
print("\n\n6. MISTRIAGE STATISTICAL ANALYSIS")
print("-"*80)

if 'mistriage' in df_clean.columns:
    mistriage_rate = df_clean['mistriage'].value_counts(normalize=True) * 100
    print(f"\nMistriage Rate: {mistriage_rate[1]:.2f}%")
    
    # Analyze factors associated with mistriage
    mistriage_factors = []
    for var in numeric_features + categorical_vars:
        if var in df_clean.columns and var != 'KTAS_expert':
            if var in numeric_features:
                # T-test
                correct = df_clean[df_clean['mistriage'] == 0][var].dropna()
                incorrect = df_clean[df_clean['mistriage'] == 1][var].dropna()
                if len(correct) > 1 and len(incorrect) > 1:
                    t_stat, p_value = ttest_ind(correct, incorrect)
                    mistriage_factors.append({
                        'Variable': var,
                        'Correct Mean': correct.mean(),
                        'Mistriage Mean': incorrect.mean(),
                        'P-value': p_value,
                        'Significant': 'Yes' if p_value < 0.05 else 'No'
                    })
    
    mistriage_df = pd.DataFrame(mistriage_factors)
    mistriage_df = mistriage_df.sort_values('P-value')
    print("\nFactors Associated with Mistriage:")
    print(mistriage_df.to_string(index=False))

# ============================================================================
# 7. CORRELATION NETWORK ANALYSIS
# ============================================================================
print("\n\n7. STRONG CORRELATION PAIRS")
print("-"*80)

# Find strong correlations (|r| > 0.3)
strong_corr_pairs = []
for i in range(len(corr_pearson.columns)):
    for j in range(i+1, len(corr_pearson.columns)):
        corr_val = corr_pearson.iloc[i, j]
        if abs(corr_val) > 0.3:
            strong_corr_pairs.append({
                'Variable 1': corr_pearson.columns[i],
                'Variable 2': corr_pearson.columns[j],
                'Correlation': corr_val
            })

strong_corr_df = pd.DataFrame(strong_corr_pairs)
strong_corr_df = strong_corr_df.sort_values('Correlation', key=abs, ascending=False)
print(strong_corr_df.to_string(index=False))

# ============================================================================
# 8. SUMMARY STATISTICS REPORT
# ============================================================================
print("\n\n" + "="*80)
print("STATISTICAL ANALYSIS SUMMARY")
print("="*80)

print("\n✓ Correlation Analysis: Completed")
print("  - Pearson and Spearman correlation matrices generated")
print("  - Feature correlations with target variable analyzed")

print("\n✓ Statistical Tests: Completed")
print("  - Chi-square tests for categorical variables")
print("  - T-tests for continuous variables")
print("  - ANOVA for variance analysis")

print("\n✓ Feature Importance: Completed")
print("  - Chi-square and F-test feature importance calculated")

print("\n✓ Visualizations: Generated")
print("  - correlation_matrices.png")
print("  - target_correlations.png")
print("  - chi2_tests.png")
print("  - anova_results.png")
print("  - feature_importance.png")
print("  - vital_signs_by_severity.png")

print("\n" + "="*80)
print("Analysis Complete!")
print("="*80)

