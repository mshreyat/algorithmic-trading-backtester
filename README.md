# Algorithmic Trading Backtester

A Python-based quantitative trading research tool that allows users to test trading strategies on historical market data and evaluate their performance before real-world deployment.

This project implements a **Moving Average Crossover Strategy**, simulates trading decisions on historical stock prices, and compares the strategy performance with a **Buy & Hold benchmark**.

---

## Project Overview

Algorithmic trading systems must be tested on historical data before real deployment. This process is known as **backtesting**.

This project simulates trading using historical stock prices and answers the question:

> If this trading strategy had been used in the past, how much profit would it generate?

The system performs the following pipeline:

1. Download historical stock market data
2. Compute technical indicators
3. Generate trading signals
4. Simulate trades
5. Evaluate performance metrics
6. Visualize results

---

## Architecture

```
Market Data
     │
     ▼
Data Loader
     │
     ▼
Indicator Engine
(Moving Averages)
     │
     ▼
Strategy Engine
(Buy / Sell Signals)
     │
     ▼
Backtesting Engine
(Trade Simulation)
     │
     ▼
Performance Metrics
(Return, Sharpe Ratio)
     │
     ▼
Visualization
(Charts & Portfolio Growth)
```

---

## Strategy Implemented

### Moving Average Crossover Strategy

Trading rules:

* **BUY** when Short Moving Average crosses above Long Moving Average
* **SELL** when Short Moving Average crosses below Long Moving Average

Short-term moving averages react faster to price changes, while long-term averages capture overall trend direction.

---

## Performance Metrics

The following metrics are calculated:

| Metric           | Description                           |
| ---------------- | ------------------------------------- |
| Total Return     | Overall profitability of the strategy |
| Sharpe Ratio     | Risk-adjusted return                  |
| Maximum Drawdown | Largest portfolio drop from peak      |

---

## Features

* Historical market data download
* Moving average indicator calculation
* Automated signal generation
* Portfolio simulation engine
* Strategy vs Buy-and-Hold comparison
* Performance analytics
* Visualization of trading signals

---

## Technologies Used

* Python
* Pandas
* NumPy
* yfinance
* Matplotlib

---

## Project Structure

```
algorithmic-trading-backtester
│
├── data
│   └── data_loader.py
│
├── indicators
│   └── moving_average.py
│
├── strategies
│   └── ma_crossover.py
│
├── engine
│   └── backtester.py
│
├── metrics
│   └── performance.py
│
├── visualization
│   └── plots.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/algorithmic-trading-backtester.git
```

Navigate to the project folder:

```
cd algorithmic-trading-backtester
```

Create a virtual environment:

```
python -m venv venv
```

Activate the environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Running the Project

Run the main program:

```
python main.py
```

The program will:

* download stock data
* compute indicators
* generate signals
* simulate trades
* display charts

---

## Example Output

Example performance metrics:

```
Final Portfolio Value: 12450
Total Return: 0.245
Sharpe Ratio: 1.32
Max Drawdown: -0.11
```

---

## Screenshots

### Trading Signals

<img width="1597" height="826" alt="image" src="https://github.com/user-attachments/assets/0dac0f8b-e180-4a83-a344-f994f6131191" />


### Portfolio Growth

<img width="1619" height="799" alt="image" src="https://github.com/user-attachments/assets/9733f34d-9e83-4cab-a4a4-fb54d1133f5f" />


---

## Future Improvements

* Multiple trading strategies
* Parameter optimization
* Multi-stock portfolio simulation
* Machine learning trading signals
* Interactive dashboard

---

## Author

Shreya Malwade

---

## License

This project is for educational and research purposes.
