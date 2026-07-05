import pandas as pd
from datetime import datetime


class DataPreprocessor:

    @staticmethod
    def prepare(data):
        """
        Converts raw form data into the exact feature format
        required by the trained ML model.
        """

        # --------------------------------------------------
        # Encode Holiday
        # --------------------------------------------------
        holiday = 1 if data["holiday"] == "Holiday" else 0

        # --------------------------------------------------
        # Encode Functioning Day
        # --------------------------------------------------
        functioning_day = 1 if data["functioning_day"] == "Yes" else 0

        # --------------------------------------------------
        # Date Information
        # --------------------------------------------------
        day = int(data["day"])
        month = int(data["month"])
        year = int(data["year"])

        date = datetime(year, month, day)
        weekday = date.strftime("%A")

        # --------------------------------------------------
        # Season One-Hot Encoding
        # drop_first=True
        # Autumn = 0,0,0
        # --------------------------------------------------

        season_encoding = {
            "Spring": (1, 0, 0),
            "Summer": (0, 1, 0),
            "Winter": (0, 0, 1),
            "Autumn": (0, 0, 0)
        }

        spring, summer, winter = season_encoding.get(
            data["season"],
            (0, 0, 0)
        )

        # --------------------------------------------------
        # Weekday One-Hot Encoding
        # drop_first=True
        # Friday = 0,0,0,0,0,0
        # --------------------------------------------------

        weekday_encoding = {
            "Monday":    (1, 0, 0, 0, 0, 0),
            "Saturday":  (0, 1, 0, 0, 0, 0),
            "Sunday":    (0, 0, 1, 0, 0, 0),
            "Thursday":  (0, 0, 0, 1, 0, 0),
            "Tuesday":   (0, 0, 0, 0, 1, 0),
            "Wednesday": (0, 0, 0, 0, 0, 1),
            "Friday":    (0, 0, 0, 0, 0, 0)
        }

        (
            monday,
            saturday,
            sunday,
            thursday,
            tuesday,
            wednesday
        ) = weekday_encoding.get(
            weekday,
            (0, 0, 0, 0, 0, 0)
        )

        # --------------------------------------------------
        # Final DataFrame
        # IMPORTANT:
        # Column order MUST match training data
        # --------------------------------------------------

        df = pd.DataFrame({

            "Hour": [float(data["hour"])],

            "Temperature(°C)": [float(data["temperature"])],

            "Humidity(%)": [float(data["humidity"])],

            "Wind speed (m/s)": [float(data["wind_speed"])],

            "Visibility (10m)": [float(data["visibility"])],

            "Solar Radiation (MJ/m2)": [
                float(data["solar_radiation"])
            ],

            "Rainfall(mm)": [float(data["rainfall"])],

            "Snowfall (cm)": [float(data["snowfall"])],

            "Holiday": [holiday],

            "Functioning Day": [functioning_day],

            "Day": [day],

            "Month": [month],

            "Year": [year],

            "Spring": [spring],

            "Summer": [summer],

            "Winter": [winter],

            "Monday": [monday],

            "Saturday": [saturday],

            "Sunday": [sunday],

            "Thursday": [thursday],

            "Tuesday": [tuesday],

            "Wednesday": [wednesday]

        })

        return df