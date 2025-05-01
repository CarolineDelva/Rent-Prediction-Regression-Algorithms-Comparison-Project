# A Comparative Study of Regression Algorithms for Apartment Rent Prediction Using Amenities, Layout, and Neighborhood Data

## DSAN 5300 - Caroline Delva, Anile Choice
## Group 21

### Goal

The objective of this study is to compare the performance of three regression algorithms such as Linear Regression, Support Vector Regression (SVR), and Multi-Layer Perceptron (MLP) that predict apartment rent prices based on apartment features, layout, and neighborhood data.

### Directions

1. Navigate to the **scripts/data-collection** folder and execute the scripts in `apt-scrape.ipynb` and `google_api_query.ipynb` to scrape and query data from apartments.com and Google API.
2. Move to the **scripts/data-preprocessing** folder. Run the following scripts in order:
   - `apartment_file_preprocessing.ipynb` to preprocess the apartment data.
   - `dc_neighborhood_file_preprocessing.ipynb` to preprocess the neighborhood data.
   - `merging_both_files.ipynb` to merge the apartment and neighborhood datasets.
3. Next, model the data using the appropriate algorithms by running:
   - `linear.ipynb` for Linear Regression
   - `SVR.ipynb` for Support Vector Regression
   - `MLP.ipynb` for Multi-Layer Perceptron
4. The **scripts/plotting** folder contains `plots.ipynb`, which generates conceptual graphs about the topic.


### Directory Structure 

![repostructure](data/raw/repo-structure.png)


### Abstract

This study compares the performance of three regression models that predict rent prices based on apartment and neighborhood features. Feature selection was conducted using forward, backward, and stepwise methods with a random forest algorithm, where backward selection was chosen for its highest R² score of 0.628 and its selection of 35 features. Key predictors included build year and proximity to transit stations. Among the models tested, Ridge Regression performed best (R² = 0.58, RMSE = $391) and was a reliable model to predict rent. Support Vector Regression followed with moderate performance (R² = 0.55, RMSE = $501) and effectively captured the non-linear trends in the data but showed occasionally large errors. The Multi-Layer Perceptron performed the weakest (R² = 0.51, RMSE = $524) and struggled in the prediction of the rent . Overall, Ridge Regression's strong results suggest that simpler, interpretable models, informed by features, can effectively support rent prediction and offer practical insights for both renters and urban planners