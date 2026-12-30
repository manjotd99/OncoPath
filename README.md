# OncoPath
### Computational Immuno-Oncology & Translational Therapeutic Discovery

## Overview

OncoPath is an in-development computational research platform designed to investigate molecular mechanisms underlying cancer progression, immune evasion, and metabolic adaptation through single-cell genomics and multi-omics integration.

The project focuses on small-cell lung cancer (SCLC), comparing primary tumors with matched adjacent non-malignant lung tissue to characterize disease-associated cellular states, molecular signatures, and potential therapeutic vulnerabilities.

## Research Objectives

- Characterize cellular heterogeneity within the tumor microenvironment.
- Investigate immune cell states and tumor–immune interactions.
- Identify disease-associated transcriptional and metabolic signatures.
- Integrate complementary genomic and proteomic evidence.
- Prioritize candidate biomarkers and therapeutic targets for further investigation.

## Data Sources

**Primary dataset:** [OMIX002441](https://ngdc.cncb.ac.cn/omix/release/OMIX002441)

Human single-cell RNA-seq data from 11 SCLC patients, comprising 4,911 cells from primary tumors, adjacent non-malignant tissues, and relapsed tumor tissue.

## Computational Framework

- Single-cell transcriptomics
- Statistical genomics and functional pathway analysis
- Systems immunology
- Multi-omics integration
- Translational biomarker discovery
- Therapeutic target prioritization
- Reproducible scientific workflows

## Cloud Computing & Data Infrastructure

AWS-based infrastructure supports biological data acquisition, storage, and reproducible computational workflows.

- Provisioned Amazon EC2 Linux instances using AWS CLI.
- Configured VPC networking, security groups, and SSH authentication.
- Implemented remote dataset acquisition, resumable downloads, and file completeness verification.
- Transferred biological datasets securely using SCP.
- Configured Amazon S3 storage for raw and processed molecular datasets.
- Managed cloud resource lifecycles and terminated computing instances when no longer required.

## Technical Stack

**Programming & Bioinformatics:** Python · Scanpy · AnnData · pandas · NumPy · SciPy · scikit-learn

**Cloud & Infrastructure:** AWS EC2 · Amazon S3 · AWS CLI · Linux · Bash · SSH · SCP

**Scientific Software Development:** Git · GitHub · Streamlit · Python virtual environments

## Project Status

Active development — v0.1

Current focus: cloud-based data acquisition and single-cell transcriptomic characterization of the SCLC tumor microenvironment.

## Research Integrity

All analyses use publicly available research datasets. Findings and candidate therapeutic targets are exploratory and require independent validation.