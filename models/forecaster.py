import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np


class FoodPriceForecaster:
    """Baseline forecasting model for Nigerian staple food prices."""

    def __init__(self):
        self.model = LinearRegression()

    def train(self, dates: list[str], prices: list[float]):
        df = pd.DataFrame({"date": pd.to_datetime(dates), "price": prices})
        df["days"] = (df["date"] - df["date"].min()).dt.days
        X = df[["days"]]
        y = df["price"]
        self.model.fit(X, y)
        self.start_date = df["date"].min()

    def predict(self, future_date: str) -> float:
        days_ahead = (pd.to_datetime(future_date) - self.start_date).days
        prediction = self.model.predict(np.array([[days_ahead]]))
        return round(float(prediction[0]), 2)


if __name__ == "__main__":
    # Sample historical prices (NGN per measure)
    sample_dates = ["2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01"]
    sample_prices = [1200.0, 1250.0, 1310.0, 1380.0]

    forecaster = FoodPriceForecaster()
    forecaster.train(sample_dates, sample_prices)
    print("Predicted next month price (NGN):", forecaster.predict("2026-05-01"))
