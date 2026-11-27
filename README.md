# AlphaEarth crop classification benchmark | Groningen 2022

Independent remote sensing portfolio project by Ibrahim Kabore. The study compares annual precomputed AlphaEarth embeddings with conventional Sentinel-2 optical features for seven registered crop groups.

## Results

| Feature configuration | Logistic accuracy | Balanced accuracy | Macro F1 |
|---|---:|---:|---:|
| Sentinel-2 quarterly reflectance (40) | 0.9709 | 0.9105 | 0.9135 |
| Sentinel-2 reflectance + indices (48) | 0.9706 | 0.9165 | 0.9179 |
| AlphaEarth (64) | 0.9816 | 0.9407 | 0.9445 |
| Fusion (112) | 0.9850 | 0.9549 | 0.9557 |

The development-selected fusion logistic regression correctly classified 3,482 of 3,535 spatially held-out parcels (53 errors). Its four-fold development macro F1 was 0.9597 ± 0.0037 (fold SD).

Paired spatial-block bootstrap for embedding logistic minus optical-indices logistic: macro F1 difference +0.02667, percentile interval [0.00375, 0.05411], 1,000 replicates across 28 held-out blocks. This is a conditional within-region uncertainty estimate, not an independent external validation.

![Confusion matrix](figures/04_confusion.png)
![Feature benchmark](figures/04_comparison.png)

## Design and reproduction

1. Copy the notebooks to a Google Drive folder named `AlphaEarth_Crop_Benchmark` under MyDrive. Run notebook 01 in Colab using your registered Earth Engine project. It reuses the Groningen BRP subset if available or downloads the register directly.
2. Run the reference sampling and Earth Engine batch export cells. Wait until all five CSV exports complete.
3. Run notebook 02. It audits common support, freezes a 3 km spatial block holdout with a 300 m point exclusion buffer, selects regularization or RF settings using four development-only grouped folds, evaluates the matched test cohort, and exports results and GeoPackage.
4. Optionally place the generated GeoPackage in a sibling `qgis/` directory and run `build_layout.py` with QGIS Python to reproduce the print layout.

There are 12,478 reference interior points (one per parcel), 12,465 common valid samples, 109 blocks, 8,291 development samples, 3,535 test samples and 639 buffer exclusions. A 22 m inward buffer avoids parcel edges, and duplicate 20 m cells are excluded. The study uses two AlphaEarth tiles and 292 Sentinel-2 scenes from 2022; optical quarterly medians use SCL vegetation/bare soil and at least three clear observations in each quarter. All features are sampled on a common 20 m UTM grid. The majority baseline obtains accuracy 0.6999, macro F1 0.1176. Random forest comparators are reported in the aggregate CSVs.

Data references:
- [Google Satellite Embedding V1](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL)
- [Sentinel-2 harmonized surface reflectance](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED)
- [Dutch BRP 2022 register](https://service.pdok.nl/rvo/gewaspercelen/atom/downloads/brpgewaspercelen_definitief_2022.gpkg)

## Limitations

This is retrospective within-region, same-year classification. Precomputed embeddings are not fine-tuned; their information includes multiple sensors and annual context. The comparison cannot isolate architecture, demonstrate early-season forecast skill, or establish transfer to other years or regions. Point sampling does not validate every pixel of a parcel. The 300 m exclusion does not guarantee independence from foundation model spatial context. Only aggregate metrics and clean notebooks are public; no parcel-level records or model weights are redistributed.
