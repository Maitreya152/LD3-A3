# Data Analysis in Psycholinguistics: Comprehensive Report

## Section 1: Corpus Data Analysis

### 1. Dependency Distance Distribution
The distribution of dependency distances was computed for both Hindi and Telugu.

**Hindi Stats:**
- Mean Distance: 2.80
- Median Distance: 1.0
- Total Dependencies: 214,058
- Histogram: Shows a sharp decay, with the vast majority of distances being 1 or 2, but a long tail reaching up to 15-20.

**Telugu Stats:**
- Mean Distance: 1.56
- Median Distance: 1.0
- Total Dependencies: 14,077
- Histogram: Shows an even sharper decay than Hindi, with almost all dependencies being very local (distance 1).

![Dependency Distances](dependency_distances.png)

### 2. Top 10 Dependency Relations (with counts)
| Rank | Hindi Relation | Count | Telugu Relation | Count |
|---|---|---|---|---|
| 1 | ccof (Co-ordination) | 27,798 | rsym (Symbol) | 3,232 |
| 2 | k1 (Agent/Subject) | 27,710 | root (Root) | 3,185 |
| 3 | r6 (Genitive) | 23,742 | k1 (Agent/Subject) | 2,289 |
| 4 | main (Main verb) | 20,872 | nmod (Noun Modifier) | 1,430 |
| 5 | rsym (Symbol) | 20,795 | k2 (Patient/Object) | 1,394 |
| 6 | k2 (Patient/Object) | 20,618 | vmod (Verb Modifier) | 818 |
| 7 | pof (Part of) | 16,543 | adv (Adverb) | 518 |
| 8 | k7 (Locative) | 12,346 | k7p (Place Locative) | 508 |
| 9 | k7t (Time Locative) | 8,836 | k7t (Time Locative) | 497 |
| 10 | nmod (Noun Modifier) | 7,322 | r6 (Genitive) | 486 |

### 3. Syntactic Relations Comparison (Subject/Object)
- **Hindi**: `k1` (Subject) appears 27,710 times, and `k2` (Object) appears 20,618 times. The ratio of Subject to Object is approx 1.34.
- **Telugu**: `k1` (Subject) appears 2,289 times, and `k2` (Object) appears 1,394 times. The ratio is approx 1.64.
- **Comparison**: Both languages show a higher frequency of subject dependencies over object dependencies, which is expected in natural language. Telugu has a slightly higher relative frequency of subjects in this specific corpus.

### 4. Average Dependency Distances & Word Order Typology
- **Observation**: Hindi has a significantly longer average dependency distance (2.80) than Telugu (1.56).
- **Significance Testing**: A two-sample t-test resulted in **T-statistic: 105.37** and **P-value: 0.0000e+00**. This confirms that the difference in dependency distances between the two languages is highly statistically significant.
- **Typological Justification**: Both Hindi and Telugu are SOV (Subject-Object-Verb) languages. However, the significantly longer distances in Hindi suggest more frequent use of "scrambling" (flexible word order) or more complex, nested phrasal structures that separate heads from their dependents. Telugu's shorter distances suggest a more strictly local dependency structure in the analyzed treebank.

### 5. Morphological Feature Extraction
| Feature | Hindi Top Categories | Telugu Top Categories |
|---|---|---|
| **Gender (gen)** | m (100,056), f (44,938), any (42,593) | any (1,796), fn (1,490), n (630), m (438) |
| **Number (num)** | sg (143,172), pl (26,123), any (18,286) | sg (6,895), pl (2,543), any (1,452) |
| **Case (case)** | o (93,312), d (49,580), any (487) | d (4,146), o (754) |

- **Determining Most Common**: Singular number (`sg`) and masculine gender (`m`) in Hindi; Singular number (`sg`) and direct case (`d`) in Telugu are the most common features.

### 6. Morphological Patterns and Typological Distinctions
- **Indo-Aryan (Hindi)**: Shows a robust binary gender system (m/f) which is heavily marked on nouns and verbs. The high frequency of the oblique case (`o`) reflects the use of postpositions common in Indo-Aryan languages.
- **Dravidian (Telugu)**: The morphological features show a different gender-number categorization (e.g., `fn` for feminine/neuter combined), which is a classic Dravidian trait. The dominance of the direct case (`d`) suggests a different case-marking intensity or strategy compared to the Hindi treebank.

---

## Section 2: Experimental Data Analysis

### 1. RTlexdec Distribution
- **Histogram**: Plotted with 40 bins. The distribution is unimodal with a single prominent peak around 6.4.
- **Normality**: D'Agostino's K^2 test for overall RTs yielded **p-value: 8.47e-21**. Since p < 0.05, we **reject the null hypothesis** that the data is normally distributed. It is significantly right-skewed.

![RT Distribution](q1_rt_distribution.png)

### 2. Facetting by Age (Young vs Old)
- **Faceted Histogram**: Shows that older subjects have higher (slower) and more variable RTs.
- **Young Normality**: The normality test for young subjects alone yielded **p-value: 4.27e-24**. Even within the young group, the data is **not normally distributed**.

![Faceted RT](q2_rt_faceted.png)

### 3. Z-Score Analysis (Young Subjects)
- (a) **Expectations**: In a normal distribution, we expect **2.5%** for z > 1.96 and **2.5%** for z < -1.96.
- (b) **Actual**: **3.77%** have z > 1.96, and **0.35%** have z < -1.96. The upper tail is much larger than expected, justifying the visual observation of a right skew (slower outliers).
- (c) **Z > 3**: We expect **0.13%** for a normal distribution. We actually found **0.39%**.
- **Outlier Words**: Words like *lisle, shuck, lath, dram, dint, yang* have z > 3. These are **low-frequency words** that take longer to process, which is why they appear as slow outliers.

### 4. Mean vs Median Comparison
- **RTlexdec**: Mean (6.44) and Median (6.43) are very close. This is because log-transformed RTs are somewhat symmetric, even if not perfectly normal.
- **NounFrequency**: Mean (600.19) and Median (108.0). There is a massive difference here.
- **Justification**: Word frequency follows a **Zipfian distribution** (power law). A few words are extremely frequent, which pulls the mean way up, while the vast majority of words are infrequent, keeping the median lower.

### 5. T-Test: 'p' words vs others
- **T-test result**: T-statistic: -1.2081, P-value: **0.2271**.
- **Significance**: At a 95% confidence level (alpha = 0.05), the result is **not significant**.
- **Conclusion**: There is no statistical evidence that words starting with 'p' are processed faster or slower than other words.

### 6. Boxplot: Noun vs Verb RTs
- **Boxplot**: Shows typical RT ranges. Outliers appear **above** the upper whisker (slow RTs), as predicted by the right-skewed distribution.
- **fivenum comparison**:
  - Noun RT: [6.21, 6.36, 6.43, 6.52, 6.88]
  - Verb RT: [6.21, 6.35, 6.42, 6.50, 6.83]
- Median for verbs (6.42) is slightly lower than for nouns (6.43).

![Noun vs Verb Boxplot](q6_boxplot_noun_verb.png)

### 7. Bar Plot with 95% Confidence Intervals
- The bar plot shows the mean RT for nouns is slightly higher than for verbs. The error bars represent the **95% confidence interval** for the mean. The small, non-overlapping error bars suggest a stable, though small, difference in processing time between the two categories.

![Noun vs Verb Bar Plot](q7_barplot_ci.png)

### 8. Boxplot by Initial Letter
- A boxplot was created for each letter (a-z). Letters like 'q', 'x', and 'z' show wider boxes or different medians, frequently correlating with the average frequency or phonological complexity of words starting with those letters.

![RT by Initial Letter](q8_boxplot_letters.png)

### 9. Two-Consonant Starts vs Others
- **Test**: Comparison between words starting with two consonants (e.g., "slope", "train") and all others.
- **Test Choice**: Independent samples T-test (appropriate for comparing means of two independent groups).
- **Result**: T-statistic: 3.9725, P-value: **0.0001**.
- **Discussion**: The difference is **highly significant**. Words starting with two consonants have significantly higher (slower) RTs. This provides evidence for a **phonological onset complexity effect**, where processing multiple consonants at the start of a word requires additional cognitive resources compared to single-consonant or vowel-initial words.
