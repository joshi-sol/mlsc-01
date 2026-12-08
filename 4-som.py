import pandas as pd
import matplotlib.pyplot as plt
from minisom import MiniSom
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("dataset")

ids = df["CUST_ID"]
df = df.drop("CUST_ID" , axis = 1)
df = df.fillna(df.mean(numeric_only=True))

X = MinMaxScaler().fit_transform(df)
 
som = MiniSom(3 , 3 , X.shape[1] , sigma = 1.0 , learning_rate = 0.5)

som.random_weights_init(X)
som.train_random(X , 1000)

print("Quantization Error: ",som.quantization_error(X))

plt.pcolor(som.distance_map().T , cmap="bone_r")
plt.colorbar(label = "Distance")
plt.title("SOM")
plt.show()

clusters = [som.winner(x) for x in X]

result = pd.DataFrame({
    "Customer" : ids,
    "Cluster" : clusters
})

print(result)
print("\nCustomer per Neuron")
print(result["Cluster"].value_counts())