from datetime import date
import pandas as pd
from database import create_database, add_expense, get_expenses

def seed():
    create_database()
    if get_expenses():
        print('Existing records retained; no demo data inserted.')
        return
    for i, month in enumerate(pd.period_range(pd.Timestamp.today().to_period('M')-12, periods=12, freq='M')):
        for category, amount, desc in [('Food',500,'grocery supermarket'),('Bills',800,'electricity bill'),('Transport',300,'bus ticket')]:
            add_expense(amount+i*20,category,month.start_time.date(),desc)
    add_expense(4500,'Shopping',date.today(),'clothes shirt')
if __name__ == '__main__': seed()
