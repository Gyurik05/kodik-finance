import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from engine import process_analytics

st.set_page_config(page_title="Финансовый Дашборд Руководителя", layout="wide")

st.title("📊 Финансовая Аналитика 3.0: Глубокий Анализ")

# Загрузка данных
def load_data():
    return process_analytics()

try:
    data = load_data()
    monthly = data['monthly_data']

    # --- БОКОВАЯ ПАНЕЛЬ ---
    st.sidebar.header("🛠 Расширенные настройки")

    with st.sidebar.expander("📈 Доходы и Конверсия", expanded=True):
        marketing_boost = st.slider("Бюджет на маркетинг (%)", -50, 100, 0)
        price_change = st.slider("Изменение цен (%)", -20, 50, 0)
        conversion_rate = st.slider("Конверсия продаж (%)", -10, 20, 0, help="Эффективность отдела продаж")

    with st.sidebar.expander("📉 Расходы и Налоги", expanded=True):
        hiring_count = st.number_input("Найм сотрудников (чел.)", 0, 10, 0)
        tax_rate = st.selectbox("Налоговая ставка (%)", [6, 15, 20], index=0, help="УСН Доходы, Доходы-Расходы или ОСНО")
        churn_rate = st.slider("Отток клиентов (%)", 0, 20, 5, help="Ежемесячный отток текущей базы")
        rent_change = st.slider("Изменение аренды (руб.)", -50000, 100000, 0, step=5000)

    # --- БЫСТРЫЕ СЦЕНАРИИ ---
    st.sidebar.header("🚀 Быстрые сценарии")
    scenario = st.sidebar.radio("Выберите режим:", ["Ручной", "Оптимистичный", "Кризисный"])
    
    if scenario == "Оптимистичный":
        marketing_boost = 50
        price_change = 10
        conversion_rate = 5
        churn_rate = 2
    elif scenario == "Кризисный":
        marketing_boost = -30
        price_change = -5
        conversion_rate = -5
        churn_rate = 15

    # --- РАСЧЕТ СИМУЛЯЦИИ ---
    base_income = data['last_month_metrics']['income']
    base_expense = data['last_month_metrics']['expense']

    # Влияние конверсии и маркетинга на доход
    income_factor = (1 + price_change/100) * (1 + marketing_boost/200) * (1 + conversion_rate/100) * (1 - churn_rate/100)
    simulated_income = base_income * income_factor
    
    # Расходы
    marketing_cost_increase = (base_expense * 0.2) * (marketing_boost/100)
    hiring_cost = hiring_count * 100000
    simulated_expense_pre_tax = (base_expense + marketing_cost_increase + hiring_cost + rent_change)
    
    # Налоги
    if tax_rate == 6:
        taxes = simulated_income * 0.06
    else:
        taxes = max(0, (simulated_income - simulated_expense_pre_tax) * (tax_rate/100))
    
    simulated_expense = simulated_expense_pre_tax + taxes
    simulated_profit = simulated_income - simulated_expense

    # --- МЕТРИКИ ---
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Прогноз выручки", f"{simulated_income:,.0f} ₽")
    m2.metric("Всего расходов", f"{simulated_expense:,.0f} ₽")
    m3.metric("Чистая прибыль", f"{simulated_profit:,.0f} ₽", f"{(simulated_profit/simulated_income)*100:.1f}% маржа")
    m4.metric("Налоги (прогноз)", f"{taxes:,.0f} ₽")

    # --- ГРАФИКИ-БЛИНЫ (Pie Charts) ---
    st.subheader("🥧 Структура бизнеса")
    c1, c2 = st.columns(2)
    
    with c1:
        # Блин 1: Распределение Выручки
        fig1, ax1 = plt.subplots()
        labels = ['Чистая прибыль', 'Расходы', 'Налоги']
        sizes = [max(0, simulated_profit), max(0, simulated_expense_pre_tax), max(0, taxes)]
        ax1.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=['#66b3ff','#ff9999','#99ff99'])
        ax1.set_title("Куда уходит выручка")
        st.pyplot(fig1)

    with c2:
        # Блин 2: Структура расходов
        fig2, ax2 = plt.subplots()
        exp_categories = list(data['categories'].keys())
        exp_values = list(data['categories'].values())
        # Добавляем новые расходы в блин
        if hiring_cost > 0:
            exp_categories.append('Новый найм')
            exp_values.append(hiring_cost)
        if rent_change != 0:
            exp_categories.append('Изм. аренды')
            exp_values.append(max(0, rent_change))
            
        ax2.pie(exp_values, labels=exp_categories, autopct='%1.1f%%', startangle=140)
        ax2.set_title("Распределение затрат")
        st.pyplot(fig2)

    # --- ЛИНЕЙНЫЙ ГРАФИК ---
    st.subheader("📈 Динамика и Сценарии")
    fig3, ax3 = plt.subplots(figsize=(10, 3))
    ax3.plot(monthly.index, monthly['Доход'], label='История', color='gray', alpha=0.5)
    next_month = monthly.index[-1] + pd.Timedelta(days=30)
    ax3.scatter([next_month], [simulated_income], color='blue', s=100, label='Ваш прогноз')
    ax3.plot([monthly.index[-1], next_month], [monthly['Доход'].iloc[-1], simulated_income], 'b--')
    ax3.legend()
    ax3.grid(True, alpha=0.2)
    st.pyplot(fig3)

    # --- РЕКОМЕНДАЦИИ ---
    st.subheader("🤖 Аналитический отчет")
    if simulated_profit < 0:
        st.error(f"🚨 Внимание! При текущих настройках бизнес убыточен на {abs(simulated_profit):,.0f} ₽. Нужно либо поднять конверсию, либо сократить расходы.")
    else:
        st.success(f"✅ Бизнес-модель устойчива. Точка безубыточности пройдена.")

    # --- КАЛЬКУЛЯТОР ЦЕЛИ ---
    st.markdown("---")
    st.subheader("🎯 Калькулятор цели")
    
    col_target, col_result = st.columns(2)
    with col_target:
        target_profit = st.number_input("Желаемая чистая прибыль (руб.)", min_value=0, value=int(base_income*0.5), step=50000)
    
    with col_result:
        # Обратный расчет: (Цель + Расходы) / (1 - Налог)
        # Упрощенно считаем эффективную маржу
        current_margin = simulated_profit / simulated_income if simulated_income > 0 else 0
        
        if current_margin > 0:
            required_revenue = target_profit / current_margin
            growth_needed = ((required_revenue - base_income) / base_income) * 100
            
            st.metric("Необходимая выручка", f"{required_revenue:,.0f} ₽")
            
            if required_revenue > base_income:
                st.warning(f"Нужно вырасти на {growth_needed:.1f}% от текущего уровня")
            else:
                st.success("Цель уже достигнута при текущих показателях!")
        else:
            st.error("При текущей отрицательной маржинальности цель недостижима. Сначала оптимизируйте расходы.")

except Exception as e:
    st.error(f"Ошибка: {e}")
