import numpy as np
import pickle
from tensorflow.keras.models import load_model

model = load_model("traffic_model.h5")
scaler = pickle.load(open("scaler.pkl","rb"))

def predict_congestion(last_10_counts):
    data = np.array(last_10_counts).reshape(-1,1)
    scaled = scaler.transform(data)
    X = np.array([scaled])

    prediction = model.predict(X)
    value = scaler.inverse_transform(prediction)[0][0]

    if value < 20:
        return "Low"
    elif value < 50:
        return "Medium"
    else:
        return "High"
