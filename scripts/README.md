# README Stickleback Analysis 2026
Jocelyn Leal

Analysis code and processed data for:

This repository contains everything necessary to reproduce the figures
and statistical results included and the report.qmd file.

## Overview

We took data that was collected by the Cresko Lab group of 80 threespine
stickleback (*Gasterosteus aculeatus*) from two host genotypes under two
microbiota treatments (conventional vs mono-associated; n=20 per group).
The gut gene expression of each fish was profiled with RNA-seq. The
analysis tests for genotype, microbiota, and genotype-by-microbiota
effects on gene expression.

## Data availability

| Data | Repository | Accession |
|----|----|----|
| Raw sequencing reads (FASTQ) | [NCBI SRA](https://www.ncbi.nlm.nih.gov/sra) | BioProject [PRJNA000000](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA000000) |
| Processed gene counts | [NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/) | Series [GSE000000](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE000000) |
| Sample metadata | NCBI BioSample | SAMN00000001–SAMN00000080 |
| Reference genome | [NCBI Assembly](https://www.ncbi.nlm.nih.gov/assembly) | [GCF_016920845.1](https://www.ncbi.nlm.nih.gov/assembly/GCF_016920845.1/) (GAculeatus_UGA_version5) |

Small processed files (\< 10 MB) are versioned directly in `data/`. Raw
reads are **not** stored in this repository; download them from the SRA
BioProject above (e.g. with `prefetch`/`fasterq-dump` from the [SRA
Toolkit](https://github.com/ncbi/sra-tools)).

## Repository Structure

    homework2/
    ├── README.md              <- you are here
    ├── data
    │   ├Stickle_RNAseq.tsv    <- 80 fish x 600 genes, raw coun (gitignored)
    ├── scripts/
    │   ├analyze_stickleback.py     <-grab the data file and analyze it 
    │   --report.qmd           <- rendering of repor
    |   └StickleEnvironment.yml  <-use this environment to render report (includes pandas and seaborn)
    ├── results/
    │   └── figures/

## Requirements

- Python \>= 3.10 with `pandas`, `seaborn`, `matplotlib.pyplot`, and
  `numpy`

## Reproducing the Analysis

Steps 1–2 (download and alignment) require ~200 GB of scratch space and
a cluster; most users should start at step 3 with the processed counts
already in `data/`.

``` bash

# 1. analyze the data (convert from wide to long, create summary tables, create violin and mean-variance plots. 
bash scripts/analyze_stickleback.py

#2. render report 
bash scripts/report.qmd
```

Expected runtime is about 1 minute on a laptop.
