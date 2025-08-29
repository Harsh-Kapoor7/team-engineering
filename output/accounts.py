import datetime
from typing import Dict, List

def get_share_price(symbol: str) -> float:
    prices = {
        'AAPL': 150.0,
        'TSLA': 700.0,
        'GOOGL': 2800.0
    }
    if symbol not in prices:
        raise ValueError(f'Unsupported symbol: {symbol}')
    return prices[symbol]

class Account:
    def __init__(self):
        self.balance: float = 0.0
        self.initial_deposit: float = 0.0
        self.holdings: Dict[str, int] = {}
        self.transactions: List[Dict] = []
        self.created_at: datetime.datetime = datetime.datetime.now()
    
    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError('Deposit amount must be positive.')
        self.balance += amount
        self.initial_deposit += amount
        self.transactions.append({
            'type': 'deposit',
            'amount': amount,
            'timestamp': datetime.datetime.now()
        })
    
    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError('Withdrawal amount must be positive.')
        if self.balance < amount:
            raise ValueError('Insufficient funds for withdrawal.')
        self.balance -= amount
        self.transactions.append({
            'type': 'withdraw',
            'amount': amount,
            'timestamp': datetime.datetime.now()
        })
    
    def buy_shares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity to buy must be positive.')
        price = get_share_price(symbol)
        total_cost = price * quantity
        if self.balance < total_cost:
            raise ValueError('Insufficient funds to buy shares.')
        self.balance -= total_cost
        self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
        self.transactions.append({
            'type': 'buy',
            'symbol': symbol,
            'quantity': quantity,
            'amount': total_cost,
            'timestamp': datetime.datetime.now()
        })
    
    def sell_shares(self, symbol: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity to sell must be positive.')
        if self.holdings.get(symbol, 0) < quantity:
            raise ValueError('Not enough shares to sell.')
        price = get_share_price(symbol)
        total_revenue = price * quantity
        self.balance += total_revenue
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.transactions.append({
            'type': 'sell',
            'symbol': symbol,
            'quantity': quantity,
            'amount': total_revenue,
            'timestamp': datetime.datetime.now()
        })
    
    def get_portfolio_value(self) -> float:
        shares_value = sum(
            get_share_price(symbol) * qty for symbol, qty in self.holdings.items()
        )
        return self.balance + shares_value
    
    def get_profit_loss(self) -> float:
        return self.get_portfolio_value() - self.initial_deposit
    
    def get_holdings(self) -> Dict[str, int]:
        return dict(self.holdings)
    
    def get_transactions(self) -> List[Dict]:
        return list(self.transactions)