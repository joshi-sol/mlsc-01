import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.pipeline import make_pipeline

x = pd.DataFrame({
    "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
})
y = pd.DataFrame({
    "Result": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
})

x_train , x_test , y_train , y_test = train_test_split(x , y , test_size= 0.2 , random_state=42 , stratify=y)

models = {
    "SVM" : make_pipeline(StandardScaler() , SVC(kernel="linear" , random_state=42)) , 
    "RandomForest" : RandomForestClassifier(n_estimators=10 , random_state=42)
}

results = {}
for name , model in models.items():
    model.fit(x_train , y_train)
    y_pred = model.predict(x_test)

    print(name)
    print(f"Accuracy score : {accuracy_score(y_test , y_pred)}")
    print(f"Confusion Matrix : {confusion_matrix(y_test , y_pred)}")
    print(f"Classification Report : {classification_report(y_test , y_pred)}")

    results[name] = accuracy_score(y_test , y_pred)

#comparison of models -> print the best
best_model = max(results , key=results.get)
print(f"Best Model : {best_model} with Accuracy : {results[best_model]}")