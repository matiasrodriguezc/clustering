#%%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set()
from sklearn.cluster import KMeans

#%%
# Load the data
raw_data = pd.read_csv('Categorical.csv')
# Check the data
raw_data

#%%
data = raw_data.copy()
data = data.drop(['Unnamed: 0'], axis = 1)

#%%
data_mapped = data.copy()
data_mapped['continent'] = data_mapped['continent'].map({'North America':0,'Europe':1,'Asia':2,'Africa':3,'South America':4, 'Oceania':5,'Seven seas (open ocean)':6, 'Antarctica':7})
data_mapped

#%%
x = data_mapped.iloc[:,3:4]

#%%
kmeans = KMeans(4)
kmeans.fit(x)

#%%
identified_clusters = kmeans.fit_predict(x)
identified_clusters

#%%
data_with_clusters = data_mapped.copy()
data_with_clusters['Cluster'] = identified_clusters
data_with_clusters

#%%
plt.scatter(data['Longitude'], data['Latitude'], c=data_with_clusters['Cluster'], cmap = 'rainbow')
plt.xlim(-180,180)
plt.ylim(-90, 90)
plt.show()


#%%Selecting the Number of Clusters
#WCC
kmeans.inertia_
#%%
wcss = []
# 'cl_num' is a that keeps track the highest number of clusters we want to use the WCSS method for.
# Note that 'range' doesn't include the upper boundery
cl_num = 11
for i in range (1,cl_num):
    kmeans= KMeans(i)
    kmeans.fit(x)
    wcss_iter = kmeans.inertia_
    wcss.append(wcss_iter)
wcss

#%%The Elbow Method
number_clusters = range(1,cl_num)
plt.plot(number_clusters, wcss)
plt.title('The Elbow Method')
plt.xlabel('Number of clusters')
plt.ylabel('Within-cluster Sum of Squares')
#%%
kmeans = KMeans(2)
kmeans.fit(x)
#%%
identified_clusters = kmeans.fit_predict(x)
#%%
data_with_clusters = data.copy()
data_with_clusters['Cluster'] = identified_clusters
#%%
plt.scatter(data['Longitude'], data['Latitude'], c=data_with_clusters['Cluster'], cmap = 'rainbow')
plt.xlim(-180,180)
plt.ylim(-90, 90)
plt.show()
#%%
kmeans = KMeans(3)
kmeans.fit(x)
#%%
identified_clusters = kmeans.fit_predict(x)
#%%
data_with_clusters = data.copy()
data_with_clusters['Cluster'] = identified_clusters
#%%
plt.scatter(data['Longitude'], data['Latitude'], c=data_with_clusters['Cluster'], cmap = 'rainbow')
plt.xlim(-180,180)
plt.ylim(-90, 90)
plt.show()

# %%
