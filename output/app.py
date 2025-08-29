import gradio as gr
from accounts import Account, get_share_price

account = None

def create_account():
    global account
    account = Account()
    return "Account created.", account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def deposit_funds(amount):
    if account is None:
        return "Please create an account first.", gr.update(), gr.update(), gr.update(), gr.update(), gr.update()
    try:
        account.deposit(float(amount))
        msg = f"Deposited ${amount}."
    except Exception as e:
        msg = str(e)
    return msg, account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def withdraw_funds(amount):
    if account is None:
        return "Please create an account first.", gr.update(), gr.update(), gr.update(), gr.update(), gr.update()
    try:
        account.withdraw(float(amount))
        msg = f"Withdrew ${amount}."
    except Exception as e:
        msg = str(e)
    return msg, account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def buy_shares(symbol, quantity):
    if account is None:
        return "Please create an account first.", gr.update(), gr.update(), gr.update(), gr.update(), gr.update()
    try:
        account.buy_shares(symbol, int(quantity))
        msg = f"Bought {quantity} shares of {symbol}."
    except Exception as e:
        msg = str(e)
    return msg, account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def sell_shares(symbol, quantity):
    if account is None:
        return "Please create an account first.", gr.update(), gr.update(), gr.update(), gr.update(), gr.update()
    try:
        account.sell_shares(symbol, int(quantity))
        msg = f"Sold {quantity} shares of {symbol}."
    except Exception as e:
        msg = str(e)
    return msg, account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def show_portfolio():
    if account is None:
        return "Please create an account first.", gr.update(), gr.update(), gr.update(), gr.update(), gr.update()
    return "Portfolio info updated.", account.balance, account.get_holdings(), account.get_portfolio_value(), account.get_profit_loss(), format_transactions(account.get_transactions())

def format_transactions(transactions):
    if not transactions:
        return "No transactions."
    lines = []
    for t in transactions:
        ts = t['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        if t['type'] == 'deposit':
            lines.append(f"{ts} | Deposit: ${t['amount']:.2f}")
        elif t['type'] == 'withdraw':
            lines.append(f"{ts} | Withdraw: ${t['amount']:.2f}")
        elif t['type'] == 'buy':
            lines.append(f"{ts} | Bought {t['quantity']} {t['symbol']} for ${t['amount']:.2f}")
        elif t['type'] == 'sell':
            lines.append(f"{ts} | Sold {t['quantity']} {t['symbol']} for ${t['amount']:.2f}")
    return "\n".join(lines)

with gr.Blocks() as demo:
    gr.Markdown("# Trading Simulation Account Demo")

    create_btn = gr.Button("Create Account")
    status = gr.Textbox(label="Status", value="")
    balance = gr.Number(label="Current Balance", value=0.0, interactive=False)
    holdings = gr.JSON(label="Holdings")
    portfolio_value = gr.Number(label="Portfolio Value", value=0.0, interactive=False)
    profit_loss = gr.Number(label="Profit/Loss", value=0.0, interactive=False)
    transactions = gr.Textbox(label="Transactions", value="", lines=6, interactive=False)
    
    with gr.Row():
        dep_amt = gr.Number(label="Deposit Amount", value=0.0)
        dep_btn = gr.Button("Deposit")
        wd_amt = gr.Number(label="Withdraw Amount", value=0.0)
        wd_btn = gr.Button("Withdraw")
    
    with gr.Row():
        buy_symbol = gr.Dropdown(choices=['AAPL','TSLA','GOOGL'], value='AAPL', label='Buy Symbol')
        buy_qty = gr.Number(label='Buy Quantity', value=1, precision=0)
        buy_btn = gr.Button("Buy Shares")
        sell_symbol = gr.Dropdown(choices=['AAPL','TSLA','GOOGL'], value='AAPL', label='Sell Symbol')
        sell_qty = gr.Number(label='Sell Quantity', value=1, precision=0)
        sell_btn = gr.Button("Sell Shares")
    
    show_btn = gr.Button("Show Portfolio / Refresh")

    create_btn.click(
        create_account,
        inputs=[],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )
    dep_btn.click(
        deposit_funds,
        inputs=[dep_amt],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )
    wd_btn.click(
        withdraw_funds,
        inputs=[wd_amt],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )
    buy_btn.click(
        buy_shares,
        inputs=[buy_symbol, buy_qty],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )
    sell_btn.click(
        sell_shares,
        inputs=[sell_symbol, sell_qty],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )
    show_btn.click(
        show_portfolio,
        inputs=[],
        outputs=[status, balance, holdings, portfolio_value, profit_loss, transactions]
    )

if __name__ == "__main__":
    demo.launch()