import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_squared_error, accuracy_score
import joblib

def train_models():
    df = pd.read_csv("dataset.csv")

    X = df[["S1", "S2", "S3", "S4", "S5"]]
    y_force = df["Force"]
    y_curv = df["Curvature"]
    y_orient = df["Orientation"]

    X_train, X_test, yf_train, yf_test = train_test_split(
        X, y_force, test_size=0.2, random_state=42
    )

    yc_train = y_curv.loc[X_train.index]
    yc_test = y_curv.loc[X_test.index]
    yo_train = y_orient.loc[X_train.index]
    yo_test = y_orient.loc[X_test.index]

    # Model 1: Force
    force_model = RandomForestRegressor(n_estimators=100)
    force_model.fit(X_train, yf_train)

    force_pred = force_model.predict(X_test)
    force_rmse = np.sqrt(mean_squared_error(yf_test, force_pred))

    # Cascaded: add predicted force
    X_train_cascade = X_train.copy()
    X_train_cascade["Pred_Force"] = force_model.predict(X_train)

    X_test_cascade = X_test.copy()
    X_test_cascade["Pred_Force"] = force_pred

    # Model 2: Curvature
    curv_model = RandomForestRegressor(n_estimators=100)
    curv_model.fit(X_train_cascade, yc_train)

    curv_pred = curv_model.predict(X_test_cascade)
    curv_rmse = np.sqrt(mean_squared_error(yc_test, curv_pred))

    # Model 3: Orientation
    orient_model = RandomForestClassifier(n_estimators=100)
    orient_model.fit(X_train_cascade, yo_train)

    orient_pred = orient_model.predict(X_test_cascade)
    orient_acc = accuracy_score(yo_test, orient_pred)

    print("\n=== Cascaded Model Results ===")
    print(f"Force RMSE: {force_rmse:.4f}")
    print(f"Curvature RMSE: {curv_rmse:.4f}")
    print(f"Orientation Accuracy: {orient_acc*100:.2f}%")

    joblib.dump(force_model, "force_model.pkl")
    joblib.dump(curv_model, "curv_model.pkl")
    joblib.dump(orient_model, "orient_model.pkl")

    print("\nModels saved!")

if __name__ == "__main__":
    train_models()
