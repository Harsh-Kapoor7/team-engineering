```markdown
# Module: trading_account.py

## Overview
This module defines an `Account` class that models a user's trading simulation account. It supports account creation, fund deposits and withdrawals, share buying and selling, portfolio valuation, profit/loss calculations, and transaction history tracking.  
The module also provides a `get_share_price(symbol: str) -> float` function to fetch current share prices, with a test implementation returning fixed prices for selected symbols.

---

## Class: Account

### Description
Represents a user's trading simulation account. Tracks cash balance, share holdings, initial deposit amount, and transaction history. Provides methods to perform deposits, withdrawals, share trades, and report portfolio metrics with integrity checks to prevent invalid operations.

### Attributes
- `balance: float`  
  Current cash balance available in the account.
- `initial_deposit: float`  
  Total amount the user has deposited initially (used for profit/loss calculation).
- `holdings: Dict[str, int]`  
  Dictionary mapping share symbols to number of shares held.
- `transactions: List[Dict]`  
  List of transactions made by the user in chronological order. Each transaction is a dictionary with keys: 
  - `type` ("deposit", "withdraw", "buy", "sell")  
  - `symbol` (optional, for buy/sell)  
  - `quantity` (optional, for buy/sell)  
  - `amount` (amount of money involved)  
  - `timestamp` (datetime)
- `created_at: datetime`  
  Timestamp when the account was created.

### Methods

#### `__init__(self) -> None`
- Initializes a new account with zero balance and empty holdings.
- Sets `initial_deposit` to 0.
- Initializes empty transaction list.
- Records creation timestamp.

#### `deposit(self, amount: float) -> None`
- Adds `amount` to cash balance.
- Adds `amount` to `initial_deposit`.
- Adds a "deposit" transaction.
- Raises `ValueError` if the amount is non-positive.

#### `withdraw(self, amount: float) -> None`
- Subtracts `amount` from cash balance.
- Adds a "withdraw" transaction.
- Raises `ValueError` if amount is non-positive or withdrawal would cause negative balance.

#### `buy_shares(self, symbol: str, quantity: int) -> None`
- Buys `quantity` shares of `symbol` at current price from `get_share_price(symbol)`.
- Total cost = price * quantity.
- Decrease cash balance by total cost.
- Increase holdings for the symbol by quantity.
- Adds a "buy" transaction.
- Raises `ValueError` if quantity is not positive, or if cash balance insufficient.

#### `sell_shares(self, symbol: str, quantity: int) -> None`
- Sells `quantity` shares of `symbol` at current price.
- Total revenue = price * quantity.
- Increases cash balance by total revenue.
- Decreases holdings for the symbol by quantity.
- Adds a "sell" transaction.
- Raises `ValueError` if quantity is not positive or if not enough shares owned.

#### `get_portfolio_value(self) -> float`
- Calculates total portfolio value = cash balance + sum of (shares held * current price).
- Uses `get_share_price` to get current prices.
- Returns portfolio value as float.

#### `get_profit_loss(self) -> float`
- Returns profit or loss as: (current portfolio value) - (initial_deposit).

#### `get_holdings(self) -> Dict[str, int]`
- Returns a copy of the current holdings dictionary.

#### `get_transactions(self) -> List[Dict]`
- Returns a chronological list of all transactions recorded.

---

## Function: get_share_price(symbol: str) -> float

### Description
Returns the current share price for a given symbol.

### Implementation Notes
- For testing, returns fixed prices for:  
  - "AAPL": 150.0  
  - "TSLA": 700.0  
  - "GOOGL": 2800.0  
- Raises `ValueError` for unsupported symbols.

### Signature
```python
def get_share_price(symbol: str) -> float:
```

---

## Summary

This design encapsulates account management in one class, promoting easy testing and UI integration:
- All operations mutate account state and validate inputs.
- Portfolio valuation and profit/loss use live prices from `get_share_price()`.
- Detailed transaction logs support history reporting.
- Error handling ensures no overdrafts or invalid trades.
- The single module approach simplifies deployment and extension.
```