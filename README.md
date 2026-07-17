# Binance Futures Testnet Trading Bot

A Python-based CLI Trading Bot that connects to the **Binance Futures Testnet (USDT-M)** and allows users to place **Market** and **Limit** orders. The bot includes input validation, logging, error handling, and an interactive CLI menu for an improved user experience.

---

# Features

- Connects to Binance Futures Testnet
- Place **Market Orders**
- Place **Limit Orders**
- Supports both:
  - BUY
  - SELL
- Interactive CLI Menu (Bonus Feature)
- Command-Line Argument Support
- Input Validation
- Order Summary before execution
- Order Response display
- Logging of:
  - API Requests
  - API Responses
  - Errors
- Exception Handling
- Environment Variable Support using `.env`

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── cli.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│
├── .env
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

# Technologies Used

- Python 3.x
- python-binance
- python-dotenv
- requests
- argparse
- logging

---

# Installation

## Clone the repository

```bash
git clone https://github.com/your-username/trading_bot.git

cd trading_bot
```

---

## Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate it

**Command Prompt**

```bash
venv\Scripts\activate
```

**PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Binance Futures Testnet Setup

Create an account on the Binance Futures Testnet.

https://testnet.binancefuture.com

Generate your Testnet API Key and Secret.

Create a `.env` file in the project root.

Example:

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com/fapi
```

---

# Running the Application

The application supports **two modes**.

---

## Option 1 — Interactive Menu (Bonus Feature)

Run

```bash
python main.py
```

Example

```text
======================================
 Binance Futures Trading Bot
======================================

1. Place Market Order
2. Place Limit Order
3. Exit

Choose an option:
```

The application will guide you through entering:

- Symbol
- Side
- Quantity
- Price (Limit Orders only)

Before submitting, an Order Summary is displayed for confirmation.

---

## Option 2 — Command Line Arguments

### Market Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

# Supported Order Types

## Market Order

Executes immediately at the current market price.

Example

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## Limit Order

Executes only when the market reaches the specified price.

Example

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

# Input Validation

The application validates:

- Trading Symbol
- BUY / SELL
- MARKET / LIMIT
- Quantity must be greater than zero
- Price required for LIMIT orders
- Price must be greater than zero

Invalid inputs generate descriptive error messages.

---

# Order Workflow

1. User enters order details.
2. Inputs are validated.
3. Order summary is displayed.
4. User confirms the order.
5. Bot connects to Binance Futures Testnet.
6. Order is submitted.
7. API response is displayed.
8. Activity is written to the log file.

---

# Logging

All activities are logged inside the `logs/` directory.

The log file contains:

- Bot startup
- Binance connection
- Order requests
- Successful API responses
- Errors
- Exceptions

Example

```text
INFO Starting Binance Futures Trading Bot

INFO Connecting to Binance Futures Testnet

INFO Placing MARKET order

INFO Order Response

ERROR BinanceAPIException
```

---

# Error Handling

The application handles:

- Invalid user inputs
- Binance API exceptions
- Network failures
- Missing API credentials
- Unexpected runtime exceptions

All errors are logged and displayed with user-friendly messages.

---

# Bonus Feature Implemented

This project implements the following optional bonus requirement:

**Enhanced CLI UX**

Features include:

- Interactive Menu
- User Prompts
- Order Confirmation
- Validation Messages
- Cleaner Terminal Output

---

# Requirements

```
python-binance
python-dotenv
requests
```

---

# Example Output

```text
========== ORDER SUMMARY ==========

Symbol     : BTCUSDT
Side       : BUY
Type       : MARKET
Quantity   : 0.001

Confirm Order? (Y/N): Y

========== ORDER RESPONSE ==========

Order ID       : 123456789
Status         : FILLED
Executed Qty   : 0.001
Average Price  : 108452.67

Order placed successfully.
```

---

# Assumptions

- A valid Binance Futures Testnet account is available.
- API credentials are stored in the `.env` file.
- The user has sufficient Testnet USDT balance.
- Internet connectivity is available.

---

# Future Improvements

- Stop-Limit Orders
- OCO Orders
- TWAP Orders
- Grid Trading Strategy
- Portfolio Tracking
- Position Management
- Order History
- Account Balance Display
- Streamlit Dashboard
- Real-time Price Monitoring

---

# Author

**Suyog Chavan**

B.Sc. Computer Science

Mumbai, Maharashtra, India
