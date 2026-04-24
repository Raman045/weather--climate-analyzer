import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_weather_data(file_path='climate_data.csv', years=10):
    """
    Generates a synthetic weather dataset with realistic seasonal trends.
    """
    print(f"Generating {years} years of synthetic weather data...")
    
    start_date = datetime(2014, 1, 1)
    end_date = start_date + timedelta(days=365 * years)
    dates = pd.date_range(start_date, end_date, freq='D')
    
    n = len(dates)
    
    # Base temperature with seasonal cycle (Sine wave)
    # peak in July (day 180-200), trough in Jan
    day_of_year = dates.dayofyear
    seasonal_temp = 20 + 15 * np.sin(2 * np.pi * (day_of_year - 100) / 365)
    
    # Add daily noise and a slight global warming trend (0.05 degrees per year)
    noise = np.random.normal(0, 3, n)
    trend = (dates.year - 2014) * 0.05
    temperature = seasonal_temp + noise + trend
    
    # Rainfall: Higher in specific months (e.g., Monsoon/Spring)
    # Probability of rain depends on the season
    rain_prob = 0.2 + 0.3 * np.abs(np.sin(2 * np.pi * (day_of_year - 50) / 365))
    rainfall = np.where(np.random.rand(n) < rain_prob, np.random.exponential(10, n), 0)
    
    # Humidity: Inversely related to temperature with some noise
    humidity = 60 - 0.5 * (temperature - 20) + np.random.normal(0, 5, n)
    humidity = np.clip(humidity, 20, 100)
    
    df = pd.DataFrame({
        'Date': dates,
        'Temperature': np.round(temperature, 2),
        'Rainfall': np.round(rainfall, 2),
        'Humidity': np.round(humidity, 2)
    })
    
    df.to_csv(file_path, index=False)
    print(f"Data saved to {file_path}")
    return file_path

if __name__ == "__main__":
    generate_weather_data()
