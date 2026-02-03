
# Binance Futures Testnet Trading Bot

## Setup
1. Create a Binance Futures Testnet account
2. Generate API Key & Secret
3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run Examples

### Market Order
```bash
python -m bot.cli --api-key KEY --api-secret SECRET --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Limit Order
```bash
python -m bot.cli --api-key KEY --api-secret SECRET --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 30000
```

Logs are written to `bot.log`
