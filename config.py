import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "xgboost_regressor_r2_0_947_v1.pkl"
)

SCALER_PATH = os.path.join(
    BASE_DIR,
    "models",
    "sc.pkl"
)