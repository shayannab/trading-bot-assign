# Binance Futures Testnet Trading Bot

Simple Python CLI app that places `MARKET` and `LIMIT` orders on Binance USDT-M Futures Testnet.

## Features

- Supports `BUY` and `SELL`
- Supports `MARKET` and `LIMIT`
- CLI input validation with clear error messages
- Structured project layout (`client`, `orders`, `validators`, `cli`)
- File logging for API requests, responses, and exceptions

## Project Structure

```text
trading_bot/
  bot/
    __init__.py
    client.py
    logging_config.py
    orders.py
    validators.py
  cli.py
  requirements.txt
  README.md
```

## Setup

1. Create and activate a virtual environment:
   - Windows PowerShell:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Set Binance testnet credentials:
   ```powershell
   $env:BINANCE_API_KEY="your_api_key"
   $env:BINANCE_API_SECRET="your_api_secret"
   ```

## Run Examples

From the `trading_bot` directory:

- MARKET BUY example:
  ```powershell
  python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
  ```

- LIMIT SELL example:
  ```powershell
  python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 120000
  ```

## Output

CLI prints:
- Order request summary
- Order response summary (`orderId`, `status`, `executedQty`, `avgPrice`)
- Final success/failure message

Log file:
- `logs/trading_bot.log`
- Includes API request payload, API response payload, and full exception traces

## Validation Rules

- `side` must be `BUY` or `SELL`
- `order-type` must be `MARKET` or `LIMIT`
- `quantity` must be greater than zero
- `price` is required for `LIMIT` and rejected for `MARKET`

## Assumptions

- Uses Binance USDT-M Futures Testnet endpoint via `python-binance`
- API credentials are provided via environment variables
- Quantity and price precision must still match Binance symbol filters on testnet

## Notes for Submission

- Included example log artifacts:
  - `logs/market_order.log`
  - `logs/limit_order.log`
- To replace with your real executed orders:
  1. Run both commands shown above with active testnet credentials.
  2. Copy relevant entries from `logs/trading_bot.log` into separate MARKET/LIMIT files if needed.
