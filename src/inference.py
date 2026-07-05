import pickle
import os
import numpy as np

from config import MODEL_PATH, SCALER_PATH


class BikePrediction:

    def __init__(self):

        # -------------------------------
        # Load Trained Model
        # -------------------------------

        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found:\n{MODEL_PATH}"
            )

        with open(MODEL_PATH, "rb") as file:
            self.model = pickle.load(file)

        # -------------------------------
        # Load Standard Scaler
        # -------------------------------

        if not os.path.exists(SCALER_PATH):
            raise FileNotFoundError(
                f"Scaler file not found:\n{SCALER_PATH}"
            )

        with open(SCALER_PATH, "rb") as file:
            self.scaler = pickle.load(file)

    # ==========================================
    # Prediction Method
    # ==========================================

    def predict(self, df):

        try:

            # Scale Input
            scaled_data = self.scaler.transform(df)

            # Predict
            prediction = self.model.predict(scaled_data)

            # Convert NumPy value to Python float
            prediction = float(prediction[0])

            # Bike rentals cannot be negative
            prediction = max(0, prediction)

            # Return rounded integer
            return int(round(prediction))

        except Exception as e:

            raise Exception(
                f"Prediction Error: {str(e)}"
            )