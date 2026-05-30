# Data Layout

This repository keeps lightweight metadata and tabular outputs in Git. Large raw and interim geospatial files are intentionally excluded.

Expected local folders:

```text
data/
├── metadata/
├── processed/
├── raw/
│   ├── admin_boundaries/
│   ├── auxiliary/
│   ├── dem/
│   ├── landcover/
│   └── roads/
└── interim/
```

The final notebook expects preprocessed 100 m grid-aligned rasters and vectors in `data/interim/`. See `data/metadata/preprocessing_plan.txt` and `data/metadata/run_summary.txt` for source and preprocessing notes.
