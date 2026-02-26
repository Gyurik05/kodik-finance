import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os

def create_slide(title, content, image_path=None):
    fig, ax = plt.subplots(figsize=(11.69, 8.27)) # A4 Landscape
    ax.axis('off')
    
    # Фон
    fig.patch.set_facecolor('#f0f2f6')
    
    # Заголовок
    plt.text(0.5, 0.9, title, fontsize=28, fontweight='bold', ha='center', color='#1f77b4')
    
    # Контент
    y_pos = 0.75
    for line in content:
        plt.text(0.1, y_pos, line, fontsize=18, ha='left', va='top')
        y_pos -= 0.08
        
    # Если есть картинка (график)
    if image_path and os.path.exists(image_path):
        img = plt.imread(image_path)
        newax = fig.add_axes([0.2, 0.1, 0.6, 0.45]) # Позиция картинки
        newax.imshow(img)
        newax.axis('off')
        
    plt.text(0.5, 0.05, "Сгенерировано в Kodik IDE", fontsize=10, color='gray', ha='center')
    return fig

def generate_pdf_presentation():
    output_path = "finance_case/presentation.pdf"
    
    slides = [
        {
            "title": "Kodik Finance 3.0",
            "content": [
                "Интеллектуальная аналитика для руководителя",
                "",
                "• От сырых данных до стратегии за 10 минут",
                "• ML-прогнозирование и сценарный анализ",
                "• Интерактивное моделирование будущего"
            ]
        },
        {
            "title": "Проблемы бизнеса",
            "content": [
                "• Хаос в финансовых данных",
                "• Отсутствие наглядных прогнозов",
                "• Сложность оценки влияния решений на прибыль",
                "• Ручное составление отчетов (потеря времени)"
            ]
        },
        {
            "title": "Наше решение",
            "content": [
                "1. Автоматический сбор данных из CSV",
                "2. ML-прогнозирование выручки (Scikit-learn)",
                "3. Симулятор сценариев 'Что если'",
                "4. Расчет точки безубыточности и плана найма"
            ]
        },
        {
            "title": "Визуализация и Дашборд",
            "content": ["Пример аналитического дашборда системы:"],
            "image": "finance_case/reports/dashboard.png"
        },
        {
            "title": "Результаты внедрения",
            "content": [
                "• Сокращение времени на анализ в 10 раз",
                "• Точное планирование штата и ФОТ",
                "• Готовность к рискам через сценарный анализ",
                "• Прозрачная налоговая нагрузка"
            ]
        }
    ]

    with PdfPages(output_path) as pdf:
        for slide in slides:
            fig = create_slide(slide['title'], slide['content'], slide.get('image'))
            pdf.savefig(fig)
            plt.close(fig)
            
    print(f"Презентация успешно сохранена в {output_path}")

if __name__ == "__main__":
    generate_pdf_presentation()
