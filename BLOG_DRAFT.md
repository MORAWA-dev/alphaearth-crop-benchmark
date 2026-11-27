# Do AlphaEarth embeddings improve agricultural crop classification?

I compared precomputed annual AlphaEarth satellite embeddings against Sentinel-2 quarterly reflectance and vegetation indices using the Dutch 2022 BRP crop register in Groningen. Instead of assuming that a foundation model is superior, I evaluated identical held-out parcels with both conventional and embedding features.

The common cohort contained 12,465 parcels representing seven crop groups. A frozen 3 km spatial-block test included 3,535 parcels across 28 blocks. A 300 m buffer excluded development points close to test points, and model selection used only the development folds.

The conventional optical-indices logistic model achieved macro F1 of 0.918. AlphaEarth alone reached 0.945; fusion reached 0.956, with 98.50% overall accuracy and 95.49% balanced accuracy. The paired spatial-block bootstrap estimated an embedding-only improvement of 2.67 percentage points in macro F1, with a conditional percentile interval of 0.37 to 5.41 points. Barley was the most difficult crop, often confused with wheat.

These results suggest complementary information from annual learned representations and conventional optical features. The experiment is not a test of future-year performance or a controlled isolation of architecture: AlphaEarth incorporates multiple sensors and annual context. Nor did I fine-tune the foundation model itself. The project demonstrates how strong baseline comparisons, spatial validation and uncertainty estimates can quantify the practical value of pretrained Earth observation representations.
