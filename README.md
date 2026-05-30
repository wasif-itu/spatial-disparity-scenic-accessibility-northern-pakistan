# Spatial Disparity Between Scenic Potential and Road Accessibility in Northern Pakistan

This project computes a Scenic Potential Index (SPI) and Accessibility Index (AI) for tehsils across Gilgit-Baltistan, northern Khyber Pakhtunkhwa, and Azad Jammu & Kashmir. It identifies priority regions where high scenic potential overlaps with low road accessibility.

## Repository Contents

```text
.
├── notebooks/
│   └── final_spi_ai_submission.ipynb
├── src/
│   └── spatial_analysis_utils.py
├── scripts/
│   ├── preprocess_full_study.py
│   └── run_notebook_code_cells.py
├── docs/
│   ├── proposal_updated.txt
│   ├── SPI_AI_METHODOLOGY.md
│   └── SUBMISSION_ANALYSIS_METHODOLOGY.md
├── data/
│   ├── README.md
│   ├── metadata/
│   └── processed/
├── outputs/
└── tests/
```

## Main Submission

Open and run:

```text
notebooks/final_spi_ai_submission.ipynb
```

The notebook resolves the project root automatically when launched from the repository root or a child folder. Generated outputs are written to `outputs/` and `data/processed/`.

## Results

The figures below are extracted from the rendered outputs of `notebooks/final_spi_ai_submission.ipynb`.

### Scenic Potential Raster

![Scenic Potential Index raster](docs/readme_assets/01_spi_raster.png)

### SPI and Accessibility Raster Summary

![SPI and Accessibility raster summary](docs/readme_assets/02_spi_ai_raster_summary.png)

### Tehsil-Level SPI, Accessibility, and Gap

![Tehsil-level SPI, accessibility, and gap maps](docs/readme_assets/03_tehsil_spi_ai_gap_maps.png)

### Local Spatial Clustering

![LISA cluster maps for SPI, accessibility, and gap index](docs/readme_assets/04_lisa_cluster_maps.png)

### Priority Regions

![Priority high-scenic low-accessibility regions](docs/readme_assets/05_priority_regions.png)

### Sensitivity Analysis

![SPI weighting sensitivity and priority stability](docs/readme_assets/06_sensitivity_analysis.png)

### Bivariate SPI-AI Classes

![Bivariate SPI-AI classes](docs/readme_assets/07_bivariate_spi_ai_classes.png)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data

Large raw and interim geospatial files are not tracked in Git. Place the required preprocessed rasters and vectors under `data/interim/` before running the final notebook.

See [data/README.md](data/README.md) for the expected data layout.

## Core Formulas

```text
SPI = 0.35 * Relief + 0.25 * Forest + 0.20 * Water + 0.20 * Snow
Relief = Z(0.5 * TPI_z + 0.5 * TRI_z)
```

```text
AI = exp(-lambda * t), where lambda = ln(2) / 90
```

## Project History

This repository was extracted from `wasif-itu/spatial-data-science-coursework`, preserving the real commit history for the `sds/spi_gb_north` project path. Cleanup commits on top organize the standalone submission repository.
