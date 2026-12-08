import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error , mean_squared_error , r2_score

df = pd.read_csv("data/framingham.csv")
df.fillna(df.median(numeric_only=True) , inplace=True)

X = df[['age']]
y = df['heartRate']

# x = np.array([1,2,3,4,5,6,7,8,9,10]).reshape(-1,1)
# y = np.array([30000, 35000, 40000, 45000, 50000, 55000, 60000, 65000, 70000, 75000])

model = LinearRegression()
model.fit(X , y)
y_pred = model.predict(X)

print("MSE : " , mean_squared_error(y , y_pred))
print("MAE : " , mean_absolute_error(y , y_pred))
print("RMSE : " , np.sqrt(mean_squared_error(y , y_pred)))
print("R2 Score : ", r2_score(y , y_pred))

age = float(input("Enter the age: "))
predicted = model.predict(pd.DataFrame({'age' : [age]}))
print("predicted heart rate : " , predicted[0])

plt.scatter(X , y)
plt.plot(X , y_pred)
plt.xlabel("Age")
plt.ylabel("Hear Rate")
plt.title("Linear Regression")
plt.grid()
plt.show()

# ============Logistic=======================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("data/framingham.csv")
df.fillna(df.median(numeric_only=True), inplace=True)

X = df[['glucose']]
y = df['diabetes']

# X = np.array([1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9]).reshape(-1, 1)
# y = np.array([0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1])

model = LogisticRegression()
model.fit(X, y)

y_pred = model.predict(X)

accuracy = accuracy_score(y, y_pred)
print("Accuracy:", accuracy * 100, "%")
print("Error Rate:", (1 - accuracy) * 100, "%")

glucose = float(input("Enter Glucose Level: "))
user = pd.DataFrame({'glucose': [glucose]})

prediction = model.predict(user)[0]
probability = model.predict_proba(user)[0][1]

print("Probability of Diabetes:", round(probability * 100 , 2), "%")

if prediction == 1:
    print("Diabetic")
else:
    print("Not Diabetic")

# plt.plot(glucose_range, probabilities, color='red')
plt.plot(X , y_pred, color='red')
plt.xlabel("Glucose")
plt.ylabel("Probability of Diabetes")
plt.title("Logistic Regression")
plt.grid()
plt.show()