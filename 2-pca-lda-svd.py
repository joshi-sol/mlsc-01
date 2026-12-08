import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# df = pd.read_csv("2.csv")
# X = df.drop("Result", axis=1)
# y = df["Result"]
X = pd.DataFrame({
    'Feature1': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Feature2': [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    'Feature3': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
})
y = pd.DataFrame({
    'Result': [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
})

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42, stratify=y)

# 2. Scaling (Zaroori hai PCA, SVD aur LDA ke liye)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Ek simple function jo har method ke baad model train aur test karega
def evaluate(name, X_tr, X_te):
    model = LogisticRegression()
    model.fit(X_tr, y_train)
    y_pred = model.predict(X_te)
    acc = accuracy_score(y_test, y_pred)
    print(f"{name} -> Shape: {X_tr.shape}, Accuracy: {acc:.2f}")

# 3. PCA (Features kam karta hai variance ke basis par)
pca = PCA(n_components=2)
evaluate("PCA", pca.fit_transform(X_train), pca.transform(X_test))

# 4. SVD (PCA jaisa hi hai, bas direct sklearn se bina matrix math ke)
svd = TruncatedSVD(n_components=2)
evaluate("SVD", svd.fit_transform(X_train), svd.transform(X_test))

# 5. LDA (Classes ko alag karne ke liye 'y_train' ka bhi use karta hai)
lda = LinearDiscriminantAnalysis(n_components=1)
evaluate("LDA", lda.fit_transform(X_train, y_train), lda.transform(X_test))



#plotting - pca
plt.plot(range(1 , len(pca.explained_variance_ratio_)+1) , pca.explained_variance_ratio_ , marker='o' , label='PCA')
plt.xlabel("Number of Components")
plt.ylabel("Explained Variance Ratio")
plt.title("Explained Variance Ratio for PCA")
plt.grid()
plt.show()

#plotting - svd
plt.plot(range(1 , len(svd.explained_variance_ratio_)+1) , svd.explained_variance_ratio_ , marker='o' , label='SVD')    
plt.xlabel("Number of Components")
plt.ylabel("Explained Variance Ratio")
plt.title("Explained Variance Ratio for SVD")
plt.grid()
plt.show()

#plotting - lda
plt.plot(range(1 , len(lda.explained_variance_ratio_)+1) , lda.explained_variance_ratio_ , marker='o' , label='LDA')
plt.xlabel("Number of Components")  
plt.ylabel("Explained Variance Ratio")
plt.title("Explained Variance Ratio for LDA")
plt.grid()
plt.show()    