import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

def parse_conll(file_path):
    sentences = []
    current_sentence = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                if current_sentence:
                    sentences.append(current_sentence)
                    current_sentence = []
                continue
            parts = line.split('\t')
            if len(parts) >= 10:
                # ID, FORM, LEMMA, UPOS, XPOS, FEATS, HEAD, DEPREL, DEPS, MISC
                # But some formats differ. Standard CoNLL-U:
                # 0: ID, 1: FORM, 2: LEMMA, 3: UPOS, 4: XPOS, 5: FEATS, 6: HEAD, 7: DEPREL
                current_sentence.append(parts)
        if current_sentence:
            sentences.append(current_sentence)
    return sentences

def analyze_treebank(sentences, lang_name):
    distances = []
    deprels = []
    morph_feats = []
    
    for sent in sentences:
        for word in sent:
            try:
                word_id = int(word[0])
                head_id = int(word[6])
                deprel = word[7]
                feats = word[5]
                
                # Dependency distance: |Head - Dependent|
                # Root often has head 0, distance 0 or ignored
                if head_id != 0:
                    distances.append(abs(head_id - word_id))
                
                deprels.append(deprel)
                
                # Extract morphological features
                # Format: cat-n|gen-m|num-sg|pers-3|case-o|vib-0_का|tam-0|chunkId-NP6|stype-|voicetype-
                if '|' in feats:
                    feat_dict = {}
                    for f in feats.split('|'):
                        if '-' in f:
                            k, v = f.split('-', 1)
                            if v:
                                feat_dict[k] = v
                    morph_feats.append(feat_dict)
            except (ValueError, IndexError):
                continue
                
    dist_series = pd.Series(distances)
    stats = {
        'mean': dist_series.mean(),
        'median': dist_series.median(),
        'count': len(dist_series)
    }
    
    deprel_counts = pd.Series(deprels).value_counts()
    
    # Morphological features analysis
    morph_df = pd.DataFrame(morph_feats)
    common_feats = {}
    if not morph_df.empty:
        for col in morph_df.columns:
            common_feats[col] = morph_df[col].value_counts().head(5).to_dict()

    return dist_series, stats, deprel_counts, common_feats

def run_analysis():
    # Telugu
    telugu_file = '/Users/maitreyachitale/Desktop/LD3/A3/telugu_treebank/iiit_hcu_intra_chunk_v1.conll'
    tel_sentences = parse_conll(telugu_file)
    tel_dist, tel_stats, tel_deprel, tel_morph = analyze_treebank(tel_sentences, 'Telugu')
    
    # Hindi
    hindi_base = '/Users/maitreyachitale/Desktop/LD3/A3/HDTB_pre_release_version-0.05/InterChunk/CoNLL/utf'
    hindi_sentences = []
    for root, dirs, files in os.walk(hindi_base):
        for file in files:
            if file.endswith('.dat'):
                hindi_sentences.extend(parse_conll(os.path.join(root, file)))
    
    hin_dist, hin_stats, hin_deprel, hin_morph = analyze_treebank(hindi_sentences, 'Hindi')
    
    # Significance testing for distances
    t_stat_dist, p_val_dist = stats.ttest_ind(hin_dist, tel_dist, equal_var=False)
    
    print("--- Hindi Stats ---")
    print(hin_stats)
    print("\nTop 10 DepRels (Hindi):")
    print(hin_deprel.head(10))
    
    print("\n--- Telugu Stats ---")
    print(tel_stats)
    print("\nTop 10 DepRels (Telugu):")
    print(tel_deprel.head(10))
    
    print("\n--- Distance Significance Testing ---")
    print(f"T-statistic: {t_stat_dist:.4f}, P-value: {p_val_dist:.4e}")
    
    # Histogram of distances
    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    plt.hist(hin_dist, bins=range(0, 20), alpha=0.7, color='blue', edgecolor='black')
    plt.title('Hindi Dependency Distances')
    plt.xlabel('Distance')
    plt.ylabel('Frequency')
    
    plt.subplot(1, 2, 2)
    plt.hist(tel_dist, bins=range(0, 20), alpha=0.7, color='green', edgecolor='black')
    plt.title('Telugu Dependency Distances')
    plt.xlabel('Distance')
    plt.ylabel('Frequency')
    
    plt.tight_layout()
    plt.savefig('/Users/maitreyachitale/Desktop/LD3/A3/dependency_distances.png')
    plt.close()

    # morphological summary
    print("\n--- Hindi Morph Features ---")
    for k, v in hin_morph.items():
        if k in ['gen', 'num', 'case']:
            print(f"{k}: {v}")
            
    print("\n--- Telugu Morph Features ---")
    for k, v in tel_morph.items():
        if k in ['gen', 'num', 'case']:
            print(f"{k}: {v}")

if __name__ == "__main__":
    run_analysis()
