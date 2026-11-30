#!/usr/bin/env python 3

#Import necessary statements

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

"""1. Reshape Data into long format"""
stickle_wide = pd.read_csv('data/Stickle_RNAseq.tsv', sep='\t')
stickle_long = stickle_wide.melt(                      # melt = pivot_longer
    id_vars=["Individual", "Genotype", "Microbiota", "Geno&Micro"],
    var_name="Gene", value_name="Count")
stickle_long = stickle_long.sort_values(
    by=['Individual', 'Gene'],
    key=lambda col: col.str.extract(r'(\d+)')[0].astype(int) if col.name == 'Gene' else col
).reset_index(drop=True)

"""2. Gene Choices"""
# Four genes: Gene171, Gene207, Gene500, Gene584- just chose ones I thought were interesting
#Gene171- extremely low variance, low appearance throughout all fish
#Gene207- low variance, number of appearances decreases as the treatment changes. 
#Gene500- Appearance gets higher at one specific treatment
#Gene584- Very high appearances in each fish, high variance.

"""3. Write a per-group summary"""
stickle_summary = (
    stickle_long[stickle_long['Gene'].isin(['Gene584', 'Gene207', 'Gene500', 'Gene171'])]
    .groupby(['Geno&Micro', 'Gene'], as_index=False)['Count']
    .agg(
        Mean='mean',
        SD='std',
        Median='median',
        Min='min',
        Max='max',
        N='count'
    )
    .sort_values(
        by=['Gene', 'Geno&Micro'],
        key=lambda col: col.str.extract(r'(\d+)')[0].astype(int) if col.name == 'Gene' else col
    )
    .reset_index(drop=True)
)
stickle_summary.to_csv("results/group_stickle_summary", index=False)

"""4. Compute Mean and Variance and Make Table"""

stickle_stats = (
    stickle_long.groupby('Gene', as_index=False)['Count']
    .agg(
        Mean='mean',
        Variance='var'
    )
    .sort_values(
        by='Gene',
        key=lambda col: col.str.extract(r'(\d+)')[0].astype(int)
    )
    .reset_index(drop=True)
)
stickle_stats.to_csv("results/group_stickle_summary", index=False)

"""5. Save Violin and Mean-Variance Plots"""

#Violin Plot
stickle = pd.read_csv("data/Stickle_RNAseq.tsv", sep="\t")

stickle_long = stickle.melt(
    id_vars=["Individual", "Genotype", "Microbiota", "Geno&Micro"],
    var_name="gene", value_name="count")

long4 = stickle_long[stickle_long["gene"].isin(["Gene171", "Gene207", "Gene500", "Gene584"])]
g = sns.catplot(data=long4, x="Genotype", y="count", hue="Microbiota",
                col="gene", col_wrap=2, kind="violin", inner="point",
                palette=["#440154", "#35b779"], sharey=False, height=2.6, aspect=1.3)
g.set_axis_labels("Host genotype", "Read count")
g.set_titles("{col_name}")
g.figure.suptitle("Stickleback gut RNA-seq", y=1.02)

plt.savefig("results/4gene_violin.svg", bbox_inches="tight")
plt.savefig("results/4gene_violin.png", bbox_inches="tight")

#Mean-Variance Scatter Plot
genes = [c for c in stickle_wide.columns if c.startswith("Gene")]
mv = pd.DataFrame({"mean": stickle_wide[genes].mean(), "var": stickle_wide[genes].var()})

fig, ax = plt.subplots()
ax.scatter(mv["mean"], mv["var"], s=10, alpha=0.4, color="#31688e")
lims = np.array([mv["mean"].min() / 2, mv["mean"].max() * 2])
ax.plot(lims, lims, ls="--", color="black")              # variance = mean
ax.set(xscale="log", yscale="log",
       xlabel="Mean count per gene (log)", ylabel="Variance (log)",
       title="Mean vs Variance for all 600 genes")

plt.savefig("results/total_mean_variance.svg")
plt.savefig("results/total_mean_variance.png")
