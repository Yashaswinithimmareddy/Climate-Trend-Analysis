import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import os

def forecast_climate(data_path="data/cleaned_climate_data.csv", image_dir="images", output_dir="outputs"):
    """
    Uses Simple Linear Regression to forecast the long-term climate trend for the next 2 years.
    """
    print("Running Climate Forecasting Module...")
    df = pd.read_csv(data_path, parse_dates=['Date'])
    
    os.makedirs(image_dir, exist_ok=True)
    
    # We will forecast the 365-day moving average since daily forecasting needs advanced models (like LSTM or Prophet)
    # The moving average represents the 'climate trend' rather than 'daily weather'
    df['Temp_365d_MA'] = df['Temperature_C'].rolling(window=365).mean()
    
    # Drop NaNs from rolling average
    trend_data = df.dropna(subset=['Temp_365d_MA']).copy()
    
    # Convert dates to ordinal mapping for simple regression
    trend_data['Dates_Ordinal'] = trend_data['Date'].map(pd.Timestamp.toordinal)
    
    X = trend_data[['Dates_Ordinal']]
    y = trend_data['Temp_365d_MA']
    
    # Train the model
    model = LinearRegression()
    model.fit(X, y)
    
    # Predict future dates (next 2 years = 730 days)
    last_date = trend_data['Date'].max()
    future_dates = [last_date + pd.Timedelta(days=i) for i in range(1, 731)]
    future_ordinals = np.array([d.toordinal() for d in future_dates]).reshape(-1, 1)
    
    future_predictions = model.predict(future_ordinals)
    
    # Plot historical data + future forecast
    plt.figure(figsize=(12, 6))
    plt.plot(trend_data['Date'], trend_data['Temp_365d_MA'], label="Historical Trend (1-Yr MA)", color="blue")
    plt.plot(future_dates, future_predictions, label="Future Forecast (Linear Trend)", color="orange", linestyle="--")
    
    plt.title("Climate Forecasting: Temperature Trend Prediction (Next 2 Years)")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.savefig(os.path.join(image_dir, "climate_forecast.png"), bbox_inches='tight')
    plt.close()
    
    # Save forecast table
    forecast_df = pd.DataFrame({
        'Forecast_Date': future_dates,
        'Predicted_Temperature_Trend_C': future_predictions
    })
    forecast_df.to_csv(os.path.join(output_dir, "future_climate_forecast.csv"), index=False)
    
    print(f"Forecasting complete. Trend expected to reach {future_predictions[-1]:.2f}°C by {future_dates[-1].date()}.")
    print(f"Results saved to '{image_dir}/' and '{output_dir}/'")

if __name__ == "__main__":
    forecast_climate()
