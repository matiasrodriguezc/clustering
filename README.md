# K-Means Clustering Examples in Python

This repository contains a collection of Python scripts demonstrating various applications of K-Means clustering using `scikit-learn` and `pandas`. The examples cover basic clustering, feature scaling, the "Elbow Method" for selecting $k$, and a simple approach for handling categorical data.

## Key Concepts Demonstrated

  * **K-Means Clustering:** Applying the `KMeans` algorithm from `scikit-learn` to partition data into $k$ distinct clusters.
  * **Data Visualization:** Using `matplotlib` and `seaborn` to plot the original data and the resulting clusters.
  * **Feature Scaling:** Demonstrates the importance of standardizing features using `sklearn.preprocessing.scale` before clustering, as K-Means is sensitive to the scale of data.
  * **Elbow Method:** Implementing the Elbow Method by plotting the Within-Cluster Sum of Squares (WCSS, or `kmeans.inertia_`) against different values of $k$ to help identify the optimal number of clusters.
  * **Categorical Data Handling:** A simple example of mapping categorical string data (e.g., 'continent') to numerical values so it can be used in the K-Means algorithm.

## Files in this Repository

1.  ### `simple-example-clustering.py`

      * **Purpose:** A straightforward demonstration of K-Means clustering.
      * **Dataset:** Uses `Countries-exercise.csv`.
      * **Features:** Clusters data based on `Longitude` and `Latitude`.
      * **Process:** Loads the data, applies `KMeans` with a pre-defined $k=7$, and visualizes the clusters on a 2D plot.

2.  ### `market-segmentation-with-clustering.py`

      * **Purpose:** A more detailed example focused on market segmentation, highlighting feature scaling and the Elbow Method.
      * **Dataset:** Uses `Example.csv`.
      * **Features:** Clusters data based on customer `Satisfaction` and `Loyalty`.
      * **Process:**
        1.  Performs an initial clustering on unscaled data.
        2.  Applies feature scaling using `preprocessing.scale` to standardize the data.
        3.  Implements the **Elbow Method** to find the optimal $k$ by iterating from 1 to 9 clusters and plotting the WCSS.
        4.  Re-clusters the *scaled* data with a new $k$ and visualizes the final segments.

3.  ### `clustering-categorical-data-elbow-method.py`

      * **Purpose:** Shows a basic technique for incorporating categorical data into a K-Means model.
      * **Dataset:** Uses `Categorical.csv`.
      * **Features:** Clusters data using a mapped `continent` feature.
      * **Process:**
        1.  Loads the data.
        2.  Maps the categorical `continent` column to integer values.
        3.  Applies the **Elbow Method** to the mapped categorical feature to find a suitable $k$.
        4.  Fits the `KMeans` model and visualizes the resulting clusters plotted against their `Longitude` and `Latitude`.

## Requirements

To run these scripts, you will need the following Python libraries:

  * `pandas`
  * `numpy`
  * `matplotlib`
  * `seaborn`
  * `scikit-learn` (sklearn)

You can install them using pip:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## How to Use

1.  Clone this repository to your local machine.

2.  Ensure you have the required CSV files (`Countries-exercise.csv`, `Example.csv`, `Categorical.csv`) in the same directory as the Python scripts.

3.  Run any of the Python scripts to see the clustering example:

    ```bash
    python simple-example-clustering.py
    ```

    or

    ```bash
    python market-segmentation-with-clustering.py
    ```
