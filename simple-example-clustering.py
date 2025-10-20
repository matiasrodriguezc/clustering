#%%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set()
from sklearn.cluster import KMeans


#%%
# Load the data
raw_data = pd.read_csv('Countries-exercise.csv')
# Check the data
raw_data


#%%Remove the duplicate index column from the dataset. 
data = raw_data.copy()


#%%Plot the data
plt.scatter(data['Longitude'], data['Latitude'])
plt.xlim(-180,180)
plt.ylim(-90, 90)
plt.show()


#%%Select the features
x = data.iloc[:,1:3]
x


#%%Clustering
kmeans = KMeans(7)
kmeans.fit(x)


#%%Clustering results
identified_clusters = kmeans.fit_predict(x)
identified_clusters
#%%
data_with_clusters = data.copy()
data_with_clusters['Cluster'] = identified_clusters
data_with_clusters
#%%
plt.scatter(data['Longitude'], data['Latitude'],c=data_with_clusters['Cluster'], cmap = 'rainbow')
plt.xlim(-180,180)
plt.ylim(-90, 90)
plt.show()
# %%
