from data_gen import generate_data
from engine import process_analytics
from visualizer import create_visuals
from report import generate_markdown_report
import os

def main():
    print("--- Запуск системы финансовой аналитики ---")
    
    # 1. Генерация данных (если файла нет)
    if not os.path.exists('finance_case/transactions.csv'):
        generate_data()
    
    # 2. Анализ
    print("Шаг 1: Обработка данных...")
    data = process_analytics()
    
    # 3. Визуализация
    print("Шаг 2: Создание графиков...")
    create_visuals(data)
    
    # 4. Отчет
    print("Шаг 3: Генерация финального отчета...")
    generate_markdown_report(data)
    
    print("\n--- Все задачи выполнены успешно! ---")
    print("Результаты доступны в папке finance_case/reports/")

if __name__ == "__main__":
    main()
