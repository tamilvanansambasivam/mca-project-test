import streamlit as st
import numpy as np
import joblib

force_model = joblib.load("force_model.pkl")
curv_model = joblib.load("curv_model.pkl")
orient_model = joblib.load("orient_model.pkl")

st.title("Multi-Modal Colonoscopy Sensing (Simulation)")

true_force = st.slider("True Force (N)", 0.0, 8.0, 2.0)
true_curv = st.slider("True Curvature", 0.0, 15.0, 5.0)
true_orient = st.selectbox("True Orientation (degrees)", 
                           [i*30 for i in range(12)])

O_rad = np.deg2rad(true_orient)

# Generate synthetic signals
S1 = 0.5*true_curv + 0.3*true_force + 0.2*np.sin(O_rad)
S2 = 0.4*true_curv - 0.2*true_force + 0.3*np.cos(O_rad)
S3 = 0.6*true_curv + 0.1*true_force
S4 = 0.3*true_curv + 0.4*true_force
S5 = 0.2*true_curv - 0.3*true_force + 0.1*np.sin(O_rad)

X = np.array([[S1, S2, S3, S4, S5]])

pred_force = force_model.predict(X)[0]
X_cascade = np.append(X, pred_force).reshape(1, -1)

pred_curv = curv_model.predict(X_cascade)[0]
pred_orient = orient_model.predict(X_cascade)[0] * 30

st.subheader("Predictions")
st.write(f"Predicted Force: {pred_force:.2f} N")
st.write(f"Predicted Curvature: {pred_curv:.2f}")
st.write(f"Predicted Orientation: {pred_orient}°")
