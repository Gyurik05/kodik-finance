import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data(filename='finance_case/transactions.csv'):
    np.random.seed(42)
    
    # Создаем диапазон дат за последние 24 месяца
    end_date = datetime.now().replace(day=1) - timedelta(days=1)
    start_date = end_date - timedelta(days=365*2)
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    data = []
    
    categories = {
        'Доходы': ['Продажи', 'Подписки', 'Консалтинг'],
        'Расходы': ['Аренда', 'Зарплаты', 'Маркетинг', 'ПО', 'Налоги', 'Офис']
    }
    
    for date in dates:
        # Генерируем доходы (с небольшим трендом роста и сезонностью)
        month_factor = 1 + (date.month / 12 * 0.2) # Сезонность
        trend_factor = 1 + ((date - start_date).days / 730 * 0.5) # Рост 50% за 2 года
        
        # Доходы
        if np.random.random() > 0.3: # Доходы не каждый день
            amount = np.random.uniform(5000, 15000) * month_factor * trend_factor
            cat = np.random.choice(categories['Доходы'])
            data.append([date.strftime('%Y-%m-%d'), cat, 'Доход', round(amount, 2)])
            
        # Расходы (постоянные и переменные)
        # Зарплаты и аренда раз в месяц
        if date.day == 1:
            data.append([date.strftime('%Y-%m-%d'), 'Аренда', 'Расход', 50000.00])
            data.append([date.strftime('%Y-%m-%d'), 'Зарплаты', 'Расход', 120000.00])
            
        # Маркетинг и прочее
        if np.random.random() > 0.5:
            amount = np.random.uniform(500, 5000)
            cat = np.random.choice(categories['Расходы'][2:])
            data.append([date.strftime('%Y-%m-%d'), cat, 'Расход', round(amount, 2)])

    df = pd.DataFrame(data, columns=['Дата', 'Категория', 'Тип', 'Сумма'])
    df.to_csv(filename, index=False)
    print(f"Данные успешно сгенерированы в {filename}")

if __name__ == "__main__":
    generate_data()
