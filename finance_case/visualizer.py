import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def create_visuals(data_dict):
    monthly = data_dict['monthly_data']
    forecast = data_dict['forecast']
    
    plt.style.use('ggplot')
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    
    # 1. График доходов, расходов и прибыли
    ax1.plot(monthly.index, monthly['Доход'], label='Доходы', marker='o', color='green')
    ax1.plot(monthly.index, monthly['Расход'], label='Расходы', marker='x', color='red')
    ax1.bar(monthly.index, monthly['Прибыль'], label='Прибыль', alpha=0.3, color='blue')
    
    # Добавляем прогноз
    last_date = monthly.index[-1]
    future_dates = pd.date_range(start=last_date + pd.Timedelta(days=30), periods=3, freq='ME')
    ax1.plot(future_dates, forecast, '--', label='Прогноз доходов', color='darkgreen')
    
    ax1.set_title('Финансовая динамика и прогноз')
    ax1.legend()
    ax1.grid(True)
    
    # 2. Структура расходов (Pie chart)
    expenses = data_dict['categories']
    ax2.pie(expenses.values(), labels=expenses.keys(), autopct='%1.1f%%', startangle=140)
    ax2.set_title('Структура расходов за весь период')
    
    plt.tight_layout()
    plt.savefig('finance_case/reports/dashboard.png')
    print("Дашборд сохранен в finance_case/reports/dashboard.png")

if __name__ == "__main__":
    from engine import process_analytics
    data = process_analytics()
    create_visuals(data)
