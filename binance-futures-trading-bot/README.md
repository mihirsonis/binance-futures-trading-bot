# Binance Futures Trading Bot

A Python-based command-line trading bot for Binance Futures Testnet (USDT-M). The application allows users to place MARKET and LIMIT orders using Binance Testnet APIs with proper validation, logging, and exception handling.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface (CLI) using argparse
- Input validation
- Structured project architecture
- Logging of API requests and responses
- Exception handling for API, network, and validation errors
- Environment variable support using `.env`

---

## Project Structure

```
binance-futures-trading-bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── tests/
│   └── __init__.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Requirements

- Python 3.10+
- Binance Futures Testnet Account
- API Key
- API Secret

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd binance-futures-trading-bot
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```
API_KEY=your_api_key
API_SECRET=your_api_secret
BASE_URL=https://testnet.binancefuture.com
```

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 120000
```

---

## Sample Output

```
========== ORDER REQUEST ==========

Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001

========== ORDER RESPONSE ==========

Order ID      : 18406929415
Status        : NEW
Executed Qty  : 0.0000
Average Price : N/A

Order Placed Successfully
```

---

## Logging

All API requests, responses, and errors are stored in:

```
logs/trading.log
```

Example:

```
Order Request | Symbol=BTCUSDT | Side=BUY | Type=MARKET
Order Placed | OrderID=18406929415 | Status=NEW
```

---

## Error Handling

The application handles:

- Invalid CLI input
- Invalid order parameters
- Binance API errors
- Network failures
- Unexpected exceptions

---

## Assumptions

- Only Binance Futures Testnet (USDT-M) is supported.
- LIMIT orders require a price.
- MARKET orders do not require a price.
- Users provide valid API credentials in the `.env` file.

---

## Author

Mihir Sonis