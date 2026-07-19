# hello-polymarket

## Requirements

- MetaMask account (tested with browser version)
- Polymarket account connected with MetaMask

## Setup

1. Activate the virtual environment:
```bash
venv\Scripts\activate
```

2. Add your MetaMask wallet private key (Polygon network) to the `.env` file:
```
PRIVATE_KEY=your_private_key_here
```

## Running

```bash
python test_trade.py
```

## Important esports endpoint examples
To find market slugs:
```
https://gamma-api.polymarket.com/events/slug/dota2-nologo-re-2026-01-21
```
After finding a market slug, to find token ids:
```
https://gamma-api.polymarket.com/markets/slug/dota2-nologo-re-2026-01-21-game1
```
