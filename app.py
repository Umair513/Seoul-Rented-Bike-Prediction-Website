from flask import Flask, render_template, request
from datetime import datetime

from src.preprocess import DataPreprocessor
from src.inference import BikePrediction

app = Flask(__name__)

# --------------------------------------------
# Load Model Once
# --------------------------------------------

predictor = BikePrediction()


# --------------------------------------------
# Home Page
# --------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# --------------------------------------------
# Prediction Route
# --------------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # ------------------------------------
        # Parse Selected Date
        # ------------------------------------

        selected_date = datetime.strptime(
            request.form["date"],
            "%Y-%m-%d"
        )

        # ------------------------------------
        # Collect User Input
        # ------------------------------------

        data = {

            "hour": int(request.form["hour"]),

            "temperature": float(request.form["temperature"]),

            "humidity": float(request.form["humidity"]),

            "wind_speed": float(request.form["wind_speed"]),

            "visibility": float(request.form["visibility"]),

            "solar_radiation": float(request.form["solar_radiation"]),

            "rainfall": float(request.form["rainfall"]),

            "snowfall": float(request.form["snowfall"]),

            "season": request.form["season"],

            "holiday": request.form["holiday"],

            "functioning_day": request.form["functioning_day"],

            "day": selected_date.day,

            "month": selected_date.month,

            "year": selected_date.year

        }

        # ------------------------------------
        # Preprocess Data
        # ------------------------------------

        processed_data = DataPreprocessor.prepare(data)

        # ------------------------------------
        # Predict
        # ------------------------------------

        prediction = predictor.predict(processed_data)

        # ------------------------------------
        # Render Result
        # ------------------------------------

        return render_template(
            "result.html",
            prediction=prediction,
            **data
        )

    except Exception as e:

        import traceback

        traceback.print_exc()

        return render_template(
            "result.html",
            prediction="Prediction Failed",
            error=str(e)
        )


# --------------------------------------------
# Run Application
# --------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)