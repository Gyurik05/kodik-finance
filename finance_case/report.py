def generate_markdown_report(data_dict):
    metrics = data_dict['last_month_metrics']
    forecast = data_dict['forecast']
    
    report = f"""# Финансовый отчет для руководителя
Дата формирования: {data_dict['monthly_data'].index[-1].strftime('%Y-%m-%d')}

## Ключевые показатели за последний месяц
* **Выручка:** {metrics['income']:,.2f} руб.
* **Расходы:** {metrics['expense']:,.2f} руб.
* **Чистая прибыль:** {metrics['profit']:,.2f} руб.
* **Маржинальность:** {metrics['margin']:.1f}%

## Прогноз на следующие 3 месяца
1. Месяц +1: **{forecast[0]:,.2f} руб.**
2. Месяц +2: **{forecast[1]:,.2f} руб.**
3. Месяц +3: **{forecast[2]:,.2f} руб.**

## Анализ и рекомендации
"""
    
    if metrics['margin'] < 20:
        report += "* ⚠️ **Внимание:** Низкая маржинальность. Рекомендуется пересмотреть переменные расходы.\n"
    else:
        report += "* ✅ Бизнес демонстрирует здоровую маржинальность.\n"
        
    if forecast[2] > forecast[0]:
        report += "* 📈 Наблюдается положительный тренд выручки. Можно рассмотреть увеличение маркетингового бюджета.\n"
    else:
        report += "* 📉 Прогноз показывает стагнацию или падение. Требуется анализ воронки продаж.\n"

    with open('finance_case/reports/summary.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("Отчет сохранен в finance_case/reports/summary.md")

if __name__ == "__main__":
    from engine import process_analytics
    data = process_analytics()
    generate_markdown_report(data)
