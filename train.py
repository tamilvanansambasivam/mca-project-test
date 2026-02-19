import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

df = pd.read_csv("dataset.csv")

X = df[["S1", "S2", "S3", "S4", "S5"]]
y = df[["Force", "Curvature"]]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

pred = model.predict(X_test)

force_rmse = np.sqrt(mean_squared_error(y_test["Force"], pred[:,0]))
curv_rmse = np.sqrt(mean_squared_error(y_test["Curvature"], pred[:,1]))

print("\n=== Baseline Direct Model ===")
print(f"Force RMSE: {force_rmse:.4f}")
print(f"Curvature RMSE: {curv_rmse:.4f}")
