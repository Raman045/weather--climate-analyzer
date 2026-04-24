# Weather and Climate Analyzer Demo

A simple yet powerful Python-based tool for analyzing weather and climate trends. This project uses **Pandas**, **NumPy**, and **Matplotlib/Seaborn** to process historical weather data and generate interactive-grade visualizations.

## Features
- **Automated Data Generation**: Generates 10 years of synthetic weather data with realistic seasonal cycles.
- **Trend Analysis**: Calculates yearly temperature shifts and monthly rainfall patterns.
- **Extreme Condition Detection**: Identifies heatwaves and heavy rainfall events.
- **Visual Dashboard**: Generates a high-resolution, multi-panel dashboard.
- **Detailed Reporting**: Produces a text-based summary of climate insights.

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Analysis**:
   ```bash
   python main.py
   ```

3. **View Results**:
   - Check the `outputs/` folder for `climate_dashboard.png` and `analysis_report.txt`.

## Project Structure
- `main.py`: Main orchestration script.
- `climate_analyzer.py`: Contains the `ClimateAnalyzer` class for logic and plotting.
- `data_factory.py`: Utility to generate synthetic datasets.
- `outputs/`: Directory for generated insights and graphs.

## Tech Stack
- **Python**: Core logic.
- **Pandas**: Data manipulation and aggregation.
- **NumPy**: Statistical calculations and noise generation.
- **Matplotlib & Seaborn**: Professional-grade data visualization.
