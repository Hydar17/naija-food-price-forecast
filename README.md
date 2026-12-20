# naija-food-price-forecast
AI-Powered Food Price Monitoring and Forecasting System for Nigerian Markets

An open-source platform for tracking, analyzing, and forecasting staple food prices across major markets in Nigeria. Built to help households, farmers, traders, and researchers make informed decisions amid food price volatility.

Overview

Access to reliable, localized, and up-to-date food price data across Nigerian markets is often fragmented or delayed. This project aggregates historical and crowd-sourced market price data for staple commodities (such as rice, beans, garri, maize, tomatoes, and yam) and applies time-series forecasting models to predict short- and medium-term price trends across key regional markets.

Key Features (Planned & In-Progress)

• Market Price Tracker: Centralized database of staple food prices segmented by state, market (e.g., Mile 12, Bodija, Dawanau, Wuse), and unit of measurement.
• AI Price Forecasting: Machine learning models (Prophet / ARIMA / XGBoost) to predict price movements over 7-, 30-, and 90-day windows.
• REST API: Open FastAPI endpoints allowing civic-tech developers, journalists, and researchers to query price trends programmatically.
• Interactive Dashboard: Clean web interface for visualizing historical inflation trends and comparing prices across regions.

Tech Stack

• Language: Python 3.10+
• Data & ML: Pandas, NumPy, Scikit-learn, Prophet
• Backend API: FastAPI, PostgreSQL / SQLite
• Frontend: Streamlit / React

Project Structure

Show Code

Roadmap

• [x] Project architecture and repository setup
• [ ] Data ingestion pipeline for National Bureau of Statistics (NBS) & open market datasets
• [ ] Baseline price forecasting model for top 5 staple crops
• [ ] Public REST API v1 release
• [ ] Interactive web dashboard & community data submission portal

Contributing

Contributions are welcome! Whether you are a data scientist, backend developer, or have access to verified local market price data, feel free to open an issue or submit a pull request.

License

This project is open-source and licensed under the MIT License.