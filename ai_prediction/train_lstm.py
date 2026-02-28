import numpy as np
import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
import pickle

data = pd.read_csv("traffic_data.csv")

values = data["vehicle_count"].values.reshape(-1,1)

scaler = MinMaxScaler()
scaled = scaler.fit_transform(values)

X, y = [], []

for i in range(10, len(scaled)):
    X.append(scaled[i-10:i])
    y.append(scaled[i])

X, y = np.array(X), np.array(y)

model = Sequential()
model.add(LSTM(50, return_sequences=False, input_shape=(10,1)))
model.add(Dense(1))
model.compile(optimizer="adam", loss="mse")

model.fit(X, y, epochs=10, batch_size=16)

model.save("traffic_model.h5")

pickle.dump(scaler, open("scaler.pkl","wb"))
