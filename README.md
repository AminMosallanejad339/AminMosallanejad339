<div align="center">

![Amin Mosallanejad — Bioinformatics and Multi-Omics](assets/banner.gif)

# Amin Mosallanejad

### Bioinformatics · Environmental Metagenomics · Multi-Omics

**Chemical engineering and biotechnology → 17 years in process and environmental systems → MSc Data Science → Bioinformatics**

[LinkedIn](https://www.linkedin.com/in/amin-mosallanejad) · [Portfolio](https://aminmosallanejad339.github.io/) · [Email](mailto:mosallanejadamin1400@gmail.com)

</div>

---

## Professional profile

I am transitioning my professional focus into **bioinformatics**, with particular interest in **environmental metagenomics, microbial ecology, transcriptomics, and multi-omics integration**.

My background combines chemical engineering and biotechnology, 17 years of experience in industrial utility and environmental systems, and postgraduate study in data science and data engineering. This combination shapes the questions I bring to computational biology: how do complex biological systems behave, what can the data reliably tell us, and how can computational findings be connected to real-world processes?

I am especially interested in research on microbial communities in engineered environments, including wastewater treatment systems.

**Current interests:** environmental metagenomics, microbial functional profiling, multi-omics analysis, and reproducible computational research.

**Research direction:** interested in PhD and research-assistant opportunities in environmental metagenomics and microbial ecology, as well as data-focused roles connected to water, energy, and process industries.

## Professional journey

```mermaid
flowchart LR
    A["CHEMICAL ENGINEERING<br/> & BIOTECHNOLOGY"]
    --> B["INDUSTRIAL &<br/>ENVIRONMENTAL SYSTEMS"]
    --> C["DATA SCIENCE &<br/>DATA ENGINEERING"]
    --> D["BIOINFORMATICS<br/>Multi-Omics · Metagenomics"]

    style A fill:#eaf2f8,stroke:#6b91b5,color:#243447
    style B fill:#e8f3ef,stroke:#579b7a,color:#243447
    style C fill:#fff3df,stroke:#d69a43,color:#243447
    style D fill:#123b5d,stroke:#38bdf8,color:#ffffff,stroke-width:2px
```

| Stage | What it contributes |
|---|---|
| **Chemical engineering and biotechnology** | Foundations in process behavior, biological systems, and quantitative engineering. |
| **Industrial and environmental practice** | First-hand understanding of utilities, water and wastewater treatment, desalination, process operations, and complex real-world systems. |
| **Data science and data engineering** | A computational foundation for organizing, analyzing, evaluating, and communicating complex datasets. |
| **Bioinformatics — current focus** | Applying these foundations to omics data, microbial communities, and computational biological research. |

---

## Selected research projects

These projects represent my current transition into computational biology alongside applied industrial analytics. Each repository documents its methods, results, and limitations.

| Project | Research question and approach | Selected result | Interpretation boundary |
|---|---|---|---|
| [**Environmental wastewater metagenomics**](https://github.com/AminMosallanejad339/Environmental_Metagenomics_Phase1) · [DOI](https://doi.org/10.5281/zenodo.25738770) | How do pilot industrial and municipal activated-sludge samples differ in microbial composition and inferred functional potential? Workflow includes read QC, Kraken2/Bracken, HUMAnN, and functional marker analysis. | Pilot profiles showed contrasting genus-level patterns, including *Thauera* (11.094% vs 2.617%) and *Acidovorax* (0.637% vs 12.683%). | One BioSample per category in Phase 1; descriptive findings only. Phase 2 addresses workflow validation and the remaining 10 BioSamples. |
| [**TCGA-LAML integrative multi-omics**](https://github.com/AminMosallanejad339/TCGA_LAML_Multiomics) · [DOI](https://doi.org/10.5281/zenodo.25798508) | How are RNA-seq, DNA methylation, and clinical survival patterns related in acute myeloid leukemia? Includes QC, survival analysis, PCA, adjusted cross-omics correlations, and bootstrap assessment. | 151 RNA-seq samples passed initial QC; 405,572 methylation probes retained; 22 of 100 adjusted PC-pair associations were significant. | Exploratory, single-cohort analysis; findings are not clinically validated biomarkers. |
| [**Bacillus subtilis single-cell transcriptomics**](https://github.com/AminMosallanejad339/Bacillus-subtilis-Single-Cell-Transcriptomics) | Is an Iol-high transcriptional subpopulation detectable, and is its membership stable across clustering resolutions? | 24,702 cells after QC; 763 cells in the selected Iol-high population; pairwise Jaccard similarities exceeded 0.99. | Computational stability within this dataset does not establish independent biological replication or pathway activity. |
| [**Boiler anomaly detection**](https://github.com/AminMosallanejad339/Boiler-Efficiency-Anomaly-Detection) | Can operational sensor data support anomaly detection after checking for target leakage? | Isolation Forest achieved ROC-AUC 0.97 and F1 0.44 after leakage-related features were removed. | Low F1 indicates substantial classification limitations; not presented as a deployment-ready monitoring system. |

### Selected project figures

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/AminMosallanejad339/Environmental_Metagenomics_Phase1">
        <img src="https://raw.githubusercontent.com/AminMosallanejad339/Environmental_Metagenomics_Phase1/main/results/figures/Publication_v2_Fig1_Genus_DotPlot.png" width="100%" alt="Environmental metagenomics genus-level dot plot"/>
      </a>
      <sub><strong>Environmental metagenomics</strong><br/>Genus-level pilot comparison</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/AminMosallanejad339/TCGA_LAML_Multiomics">
        <img src="https://raw.githubusercontent.com/AminMosallanejad339/TCGA_LAML_Multiomics/main/docs/figures/kaplan_meier_overall_survival.png" width="100%" alt="TCGA-LAML overall survival analysis"/>
      </a>
      <sub><strong>TCGA-LAML multi-omics</strong><br/>Overall survival analysis</sub>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/AminMosallanejad339/Bacillus-subtilis-Single-Cell-Transcriptomics">
    <img src="https://raw.githubusercontent.com/AminMosallanejad339/Bacillus-subtilis-Single-Cell-Transcriptomics/main/figures/M14_UMAP_leiden.png" width="62%" alt="Bacillus subtilis single-cell UMAP"/>
  </a>
  <br/>
  <sub><strong>Bacillus subtilis single-cell transcriptomics</strong> · UMAP and Leiden clusters</sub>
</p>

## Capabilities demonstrated in projects

| Area | Methods and tools | Evidence |
|---|---|---|
| **Metagenomics** | fastp, Kraken2, Bracken, HUMAnN, Galaxy | Wastewater metagenomics |
| **Transcriptomics and single-cell analysis** | Scanpy, Leiden clustering, marker analysis, KEGG enrichment | *B. subtilis* project; related gene-expression analyses |
| **Multi-omics and survival analysis** | PCA, Cox models, correlation analysis, FDR correction, bootstrap | TCGA-LAML |
| **Machine learning and model evaluation** | scikit-learn, Isolation Forest, SHAP, leakage assessment | Boiler anomaly detection |
| **Reproducible research** | Versioned releases, Zenodo DOI, documentation, automated checks | TCGA-LAML and other project repositories |
| **Developing next** | Nextflow/Snakemake, Docker, and HPC workflows | Current learning priorities |

## Additional projects

<details>
<summary><strong>Bioinformatics and computational biology</strong></summary>

- [LungBioAI — biomedical literature and biomarker evidence extraction](https://github.com/AminMosallanejad339/LungBioAI_Lung_Cancer_Biomarker_Intelligence)
- [GSE10072 — Lung Adenocarcinoma Differential Expression](https://github.com/AminMosallanejad339/GSE10072-Lung-Adenocarcinoma-DE-Analysis)
- [Krt8 — ADI Sensitivity Analysis](https://github.com/AminMosallanejad339/Krt8-ADI-Sensitivity-Analysis)
- [Krt8 ADI Biology](https://github.com/AminMosallanejad339/Krt8_ADI_Biology)
- [Vina Docking Validation](https://github.com/AminMosallanejad339/Vina_Docking_Validation)
- [Cross-Omics RNA–Protein Concordance](https://github.com/AminMosallanejad339/Cross_Omics_RNA_Protein_Concordance)

</details>

<details>
<summary><strong>Environmental and process engineering</strong></summary>

- [Wastewater Cost Assessment Dashboard](https://github.com/AminMosallanejad339/Wastewater-Cost-Assessment-Dashboard)
- [Clarifier Settling Model](https://github.com/AminMosallanejad339/Clarifier-Settling-Model)
- [WaterTube Boiler Designer](https://github.com/AminMosallanejad339/WaterTube-Boiler-Designer)
- [WWTP Design Engine](https://github.com/AminMosallanejad339/WWTP_Design_Engine)
- [Water Chemistry Analyzer](https://github.com/AminMosallanejad339/Water-Chemistry-Analyzer)

</details>

<details>
<summary><strong>Data engineering and automation</strong></summary>

- [NiFi–Airflow Pro](https://github.com/AminMosallanejad339/NiFi-Airflow-Pro)
- [Airflow–Elastic–MariaDB](https://github.com/AminMosallanejad339/Airflow-Elastic-MariaDB-Pro)
- [Airflow–ELK Integration](https://github.com/AminMosallanejad339/Airflow-Link-ELK-Pro)
- [Spark Technical Project](https://github.com/AminMosallanejad339/Spark-Theo-Pro)
- [Kafka Technical Project](https://github.com/AminMosallanejad339/Kafka-Theo)

</details>

## Education

| Period | Qualification |
|---|---|
| **2024–2025** | MSc Data Science and Business Analytics (Data Engineering) · Asia Pacific University, Malaysia · GPA 3.7/4.0 |
| **2013–2016** | MSc Chemical Engineering (Biotechnology) · Islamic Azad University, Quchan Branch · GPA 18.14/20 |
| **1998–2003** | BSc Chemical Engineering (Petroleum Refining) · Islamic Azad University, Gachsaran Branch |

## Industrial experience

**South Pars Gas Complex · 2007–2024**

- **Senior Utility Engineer — Phase 19 · 2017–2024**
- **Utility Supervisor / Senior Control Room Operator / Senior Field Operator — Phases 6, 7, and 8 · 2007–2017**

Experience included utility operations and troubleshooting across boilers, cryogenic nitrogen production, seawater intake, MED-TVC desalination, ion exchange, potable-water and wastewater treatment, process monitoring, Yokogawa DCS, HSE, and Permit to Work.

This experience provides practical context for my research interest in microbial communities and data-driven analysis of engineered environmental systems.

## Research interests and collaboration

I welcome conversations with academic supervisors, research groups, and interdisciplinary teams working on:

- Environmental metagenomics and microbial ecology.
- Microbial communities in engineered and wastewater treatment systems.
- Multi-omics integration and computational biology.
- Transcriptomics and single-cell analysis.
- Reproducible biological data workflows.

[LinkedIn](https://www.linkedin.com/in/amin-mosallanejad) · [Email](mailto:mosallanejadamin1400@gmail.com) · [Portfolio](https://aminmosallanejad339.github.io/)

---

<sub>Research integrity: results are reported within the scope of their datasets and methods. Pilot comparisons are descriptive; exploratory computational findings are not equivalent to independent validation, clinical evidence, or demonstrated biological activity.</sub>
