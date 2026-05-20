# Binance Futures Testnet Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI-based input
- Logging support
- Error handling
- Binance Futures Testnet integration

---

## Setup

### Create Virtual Environment

python -m venv venv

### Activate Environment

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

---

## Configure API Keys

Create a .env file:

API_KEY=your_api_key
SECRET_KEY=your_secret_key

---

## Run MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

---

## Run LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

---

## Assumptions

- Binance Futures Testnet is active
- Valid API credentials are provided