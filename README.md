# Binance Futures Testnet Trading Bot

A simple Python CLI app to place orders on Binance Futures Testnet (USDT-M).

---

## Setup

### 1. Clone the repo or download the folder

```
git clone <your-repo-url>
cd trading_bot
```

### 2. Create a virtual environment (optional but recommended)

```
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add your API credentials

Copy `.env.example` to `.env` and fill in your testnet keys:

```
cp .env.example .env
```

Then open `.env` and put your keys:
```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

You can get testnet API keys from: https://testnet.binancefuture.com

---

## How to Run

### Place a MARKET BUY order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a LIMIT SELL order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 68000
```

### Place a MARKET SELL order

```
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.1
```

---

## Sample Output

```
--- Order Request ---
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
--------------------

--- Order Response ---
  Order ID   : 3742981
  Symbol     : BTCUSDT
  Status     : FILLED
  Side       : BUY
  Type       : MARKET
  Executed   : 0.01
  Avg Price  : 67432.10
----------------------

[SUCCESS] Order placed successfully!
```

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py         # handles Binance API calls and signing
│   ├── orders.py         # order logic and print helpers
│   ├── validators.py     # input validation
│   └── logging_config.py # sets up logger
├── logs/
│   └── bot.log           # all logs go here
├── cli.py                # main entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## Assumptions

- Only USDT-M futures on testnet are supported
- For LIMIT orders, `timeInForce` is set to `GTC` (Good Till Cancelled) by default
- If `.env` file is not found, the app will ask you to enter keys manually
- Logging goes to both the console (INFO level) and `logs/bot.log` (DEBUG level)

---

## Requirements

- Python 3.8+
- Binance Futures Testnet account
