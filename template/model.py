import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv("Dataset/Crop_recommendation.csv")
x = df.iloc[:,:-1] #features
y = df.iloc[:,-1]  #labels
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
model = RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(x_train,y_train)
pickle.dump(model,open("model.pkl","wb"))
# prediction = model.predict(x_test)
# accuracy = model.score(x_test,y_test)
# print(f"Accuracy: {accuracy*100:.2f}%")
# new_featues = [[90,42,43,20.87974371,82.00274423,6.502985292000001,202.9355362]]
# predictions = model.predict(new_featues)
# print(predictions)