import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import numpy as np

def run_experimental_analysis():
    df = pd.read_csv('/Users/maitreyachitale/Desktop/LD3/A3/71f9d8eeae726770d45e2a724fe3eb05_pset_1_data.csv')
    
    # Q1: Histogram of RTlexdec
    plt.figure(figsize=(10, 6))
    # Using 30-50 bins as suggested to clearly see the distribution
    sns.histplot(df['RTlexdec'], bins=40, kde=True)
    plt.title('Distribution of RTlexdec (Overall)')
    plt.xlabel('RTlexdec (milliseconds/log scale)')
    plt.ylabel('Frequency')
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/q1_rt_distribution.png')
    plt.close()
    
    # Normality test for Q1
    k2_overall, p_overall = stats.normaltest(df['RTlexdec'])
    
    # Q2: Faceting by AgeSubject
    g = sns.FacetGrid(df, col="AgeSubject", height=5, aspect=1.2)
    g.map(sns.histplot, "RTlexdec", bins=40, kde=True)
    g.set_titles("{col_name} subjects")
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/q2_rt_faceted.png')
    plt.close()
    
    # Normality test for young subjects
    young_df = df[df['AgeSubject'] == 'young'].copy()
    k2_young, p_young = stats.normaltest(young_df['RTlexdec'])
    mu = young_df['RTlexdec'].mean()
    sd = young_df['RTlexdec'].std()
    young_df['z_score'] = (young_df['RTlexdec'] - mu) / sd
    
    z_gt_196 = (young_df['z_score'] > 1.96).mean() * 100
    z_lt_neg_196 = (young_df['z_score'] < -1.96).mean() * 100
    z_gt_3 = (young_df['z_score'] > 3).mean() * 100
    
    words_gt_3 = young_df[young_df['z_score'] > 3]['Word'].unique()
    
    # Q4: Median vs Mean
    q4_results = {
        'RTlexdec_mean': young_df['RTlexdec'].mean(),
        'RTlexdec_median': young_df['RTlexdec'].median(),
        'NounFrequency_mean': young_df['NounFrequency'].mean(),
        'NounFrequency_median': young_df['NounFrequency'].median()
    }
    
    # Q5: T-test for 'p' words
    young_df['starts_with_p'] = young_df['Word'].str.lower().str.startswith('p')
    p_words = young_df[young_df['starts_with_p']]['RTlexdec']
    other_words = young_df[~young_df['starts_with_p']]['RTlexdec']
    t_stat, p_val = stats.ttest_ind(p_words, other_words)
    
    # Q6: Boxplot Noun vs Verb RTs
    plt.figure(figsize=(8, 6))
    sns.boxplot(x='WordCategory', y='RTlexdec', data=young_df)
    plt.title('Noun vs Verb RTs (Young Subjects)')
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/q6_boxplot_noun_verb.png')
    plt.close()
    
    # fivenum-like summary
    def fivenum(data):
        return np.percentile(data, [0, 25, 50, 75, 100])
    
    noun_rt = young_df[young_df['WordCategory'] == 'N']['RTlexdec']
    verb_rt = young_df[young_df['WordCategory'] == 'V']['RTlexdec']
    
    # Q7: Bar plot with 95% CI
    plt.figure(figsize=(8, 6))
    sns.barplot(x='WordCategory', y='RTlexdec', data=young_df, errorbar=('ci', 95))
    plt.title('Mean RT (Noun vs Verb) with 95% CI')
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/q7_barplot_ci.png')
    plt.close()
    
    # Q8: Boxplot by initial letter
    young_df['initial_letter'] = young_df['Word'].str[0].str.lower()
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='initial_letter', y='RTlexdec', data=young_df.sort_values('initial_letter'))
    plt.title('RT by Initial Letter')
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/q8_boxplot_letters.png')
    plt.close()
    
    # Q9: Two consonants start
    def starts_with_two_consonants(word):
        vowels = 'aeiou'
        if len(word) < 2: return False
        return word[0].lower() not in vowels and word[1].lower() not in vowels
    
    young_df['two_consonants'] = young_df['Word'].apply(starts_with_two_consonants)
    tc_words = young_df[young_df['two_consonants']]['RTlexdec']
    other_tc_words = young_df[~young_df['two_consonants']]['RTlexdec']
    t_stat_tc, p_val_tc = stats.ttest_ind(tc_words, other_tc_words)
    
    # Printing results for report
    print("--- Q1/Q2 Normality Results ---")
    print(f"Overall Normality p-value: {p_overall:.4e}")
    print(f"Young Normality p-value: {p_young:.4e}")

    print("\n--- Q3 Results ---")
    print(f"% z > 1.96: {z_gt_196:.2f}%")
    print(f"% z < -1.96: {z_lt_neg_196:.2f}%")
    print(f"% z > 3: {z_gt_3:.2f}%")
    print(f"Words with z > 3: {words_gt_3[:10]}...")
    
    print("\n--- Q4 Results ---")
    print(q4_results)
    
    print("\n--- Q5 Results ---")
    print(f"T-statistic: {t_stat:.4f}, P-value: {p_val:.4f}")
    
    print("\n--- Q6 Results (fivenum) ---")
    print("Noun RT:", fivenum(noun_rt))
    print("Verb RT:", fivenum(verb_rt))
    
    print("\n--- Q9 Results ---")
    print(f"T-statistic (2 consonants): {t_stat_tc:.4f}, P-value: {p_val_tc:.4f}")

if __name__ == "__main__":
    run_experimental_analysis()
