import numpy as np
import pandas as pd

def generate_data(n_samples=50000, noise_level=0.1):
    np.random.seed(42)

    # Ground truth values
    F = np.random.uniform(0, 8, n_samples)          # Force (0–8 N)
    C = np.random.uniform(0, 15, n_samples)         # Curvature (0–15)
    O_class = np.random.randint(0, 12, n_samples)   # 12 orientations
    O = O_class * 30                                # Convert to degrees
    O_rad = np.deg2rad(O)

    noise = lambda: np.random.normal(0, noise_level, n_samples)

    # Synthetic sensor equations (nonlinear + coupled)
    S1 = 0.5*C + 0.3*F + 0.2*np.sin(O_rad) + noise()
    S2 = 0.4*C - 0.2*F + 0.3*np.cos(O_rad) + noise()
    S3 = 0.6*C + 0.1*F + 0.05*C*F + noise()
    S4 = 0.3*C + 0.4*F + 0.02*(C**2) + noise()
    S5 = 0.2*C - 0.3*F + 0.1*np.sin(O_rad) + noise()

    df = pd.DataFrame({
        "S1": S1, "S2": S2, "S3": S3, "S4": S4, "S5": S5,
        "Force": F,
        "Curvature": C,
        "Orientation": O_class
    })

    df.to_csv("dataset.csv", index=False)
    print("Dataset saved as dataset.csv")

if __name__ == "__main__":
    generate_data()
