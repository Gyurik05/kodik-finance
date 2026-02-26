import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime

def process_analytics(filename='finance_case/transactions.csv'):
    df = pd.read_csv(filename)
    df['Дата'] = pd.to_datetime(df['Дата'])
    
    # Ежемесячная агрегация
    monthly = df.groupby([pd.Grouper(key='Дата', freq='ME'), 'Тип'])['Сумма'].sum().unstack(fill_value=0)
    monthly['Прибыль'] = monthly['Доход'] - monthly['Расход']
    
    # Расчет KPI за последний месяц
    last_month = monthly.iloc[-1]
    total_income = last_month['Доход']
    total_expense = last_month['Расход']
    net_profit = last_month['Прибыль']
    margin = (net_profit / total_income) * 100 if total_income > 0 else 0
    
    # Прогноз на 3 месяца
    monthly['Month_Num'] = np.arange(len(monthly))
    X = monthly[['Month_Num']]
    y = monthly['Доход']
    
    model = LinearRegression()
    model.fit(X, y)
    
    future_months = np.array([[len(monthly)], [len(monthly)+1], [len(monthly)+2]])
    forecast = model.predict(future_months)
    
    return {
        'monthly_data': monthly,
        'last_month_metrics': {
            'income': total_income,
            'expense': total_expense,
            'profit': net_profit,
            'margin': margin
        },
        'forecast': forecast,
        'categories': df[df['Тип']=='Расход'].groupby('Категория')['Сумма'].sum().to_dict()
    }

if __name__ == "__main__":
    results = process_analytics()
    print("Аналитика завершена.")
    print(f"Прибыль за последний месяц: {results['last_month_metrics']['profit']:.2f}")
