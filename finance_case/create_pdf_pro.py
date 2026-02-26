import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as patches
import os

def create_slide(title, content, image_path=None, is_title=False):
    # Создаем фигуру формата A4 (альбомная)
    fig, ax = plt.subplots(figsize=(11.69, 8.27))
    ax.axis('off')
    
    # Градиентный или яркий фон
    if is_title:
        fig.patch.set_facecolor('#1E1E2F') # Темный стильный фон для титульного
        text_color = 'white'
        accent_color = '#00D1FF'
    else:
        fig.patch.set_facecolor('#FFFFFF')
        text_color = '#2D3436'
        accent_color = '#0984E3'

    # Логотип Kodik (имитация текстом и фигурой, так как файла лого нет)
    # Рисуем стилизованную иконку в углу
    rect = patches.Rectangle((0.05, 0.9), 0.12, 0.05, linewidth=0, edgecolor='none', facecolor=accent_color, alpha=0.8, transform=ax.transAxes)
    ax.add_patch(rect)
    plt.text(0.06, 0.91, "KODIK AI", fontsize=14, fontweight='black', color='white', transform=ax.transAxes)
    plt.text(0.18, 0.91, "| Finance Analytics", fontsize=10, color=text_color if not is_title else 'gray', transform=ax.transAxes)

    # Заголовок слайда
    plt.text(0.5, 0.85 if not is_title else 0.55, title, 
             fontsize=32 if is_title else 24, 
             fontweight='bold', ha='center', color=accent_color)
    
    if is_title:
        plt.text(0.5, 0.45, "Интеллектуальная система управления финансами", 
                 fontsize=18, ha='center', color='white', alpha=0.8)
        plt.text(0.5, 0.1, "2025 © Kodik AI Solutions", fontsize=10, color='gray', ha='center')
    else:
        # Контент (список)
        y_pos = 0.75
        # Если есть картинка, сдвигаем текст влево и уменьшаем ширину
        text_x = 0.05
        
        for line in content:
            if line.startswith("###"): # Подзаголовок
                plt.text(text_x, y_pos, line.replace("### ", ""), fontsize=18, fontweight='bold', ha='left', color=accent_color)
                y_pos -= 0.06
            else:
                # Разбиваем длинные строки, если нужно (простая реализация)
                plt.text(text_x, y_pos, line, fontsize=14, ha='left', va='top', color=text_color)
                y_pos -= 0.05
        
        # Если есть картинка (график)
        if image_path and os.path.exists(image_path):
            img = plt.imread(image_path)
            # Располагаем картинку справа, занимая половину слайда
            # [left, bottom, width, height]
            newax = fig.add_axes([0.55, 0.15, 0.40, 0.6]) 
            newax.imshow(img)
            newax.axis('off')
            # Рамка для картинки
            rect_img = patches.Rectangle((0.54, 0.14), 0.42, 0.62, linewidth=1, edgecolor='#DFE6E9', facecolor='none', transform=ax.transAxes)
            ax.add_patch(rect_img)

    return fig

def generate_pro_presentation():
    output_path = "finance_case/presentation_pro.pdf"
    
    slides = [
        {
            "title": "KODIK FINANCE PRO",
            "content": [],
            "is_title": True
        },
        {
            "title": "Полный функционал системы",
            "content": [
                "### 1. Сбор и обработка",
                "• Авто-импорт транзакций из любых банковских CSV",
                "• Умная категоризация доходов и расходов",
                "### 2. Предиктивная аналитика",
                "• Прогноз выручки на 3 месяца (ML Linear Regression)",
                "• Выявление сезонных трендов и аномалий",
                "### 3. Интерактивное моделирование",
                "• Симуляция 'Что если' для цен, налогов и маркетинга",
                "• Мгновенный пересчет чистой прибыли"
            ]
        },
        {
            "title": "Управление эффективностью",
            "content": [
                "### Точка безубыточности",
                "• Расчет минимального объема продаж для окупаемости",
                "• Учет изменения среднего чека в реальном времени",
                "### Налоговый оптимизатор",
                "• Сравнение режимов (УСН 6%, 15%, ОСНО)",
                "• Автоматический расчет налоговых отчислений",
                "### Юнит-экономика",
                "• Учет Churn Rate (оттока) и конверсии продаж"
            ],
            "image": "finance_case/reports/dashboard.png"
        },
        {
            "title": "Интеллектуальный HR-модуль",
            "content": [
                "### План найма на основе прибыли",
                "• Система сама считает доступный бюджет на ФОТ",
                "• Рекомендации по ролям: Продажи vs Операции",
                "• Расчет окупаемости каждого нового сотрудника",
                "",
                "### Безопасность решений",
                "• Пессимистичный сценарий развития событий",
                "• Визуальные алерты при риске кассового разрыва"
            ]
        },
        {
            "title": "Почему Kodik Finance?",
            "content": [
                "• Скорость: Отчет готов за секунды, а не часы",
                "• Точность: Математически обоснованные прогнозы",
                "• Простота: Интерфейс, понятный любому руководителю",
                "• Интеграция: Работает прямо в вашей среде Kodik"
            ]
        }
    ]

    with PdfPages(output_path) as pdf:
        for slide in slides:
            fig = create_slide(
                slide['title'], 
                slide['content'], 
                slide.get('image'), 
                slide.get('is_title', False)
            )
            pdf.savefig(fig)
            plt.close(fig)
            
    print(f"Профессиональная презентация сохранена в {output_path}")

if __name__ == "__main__":
    generate_pro_presentation()
