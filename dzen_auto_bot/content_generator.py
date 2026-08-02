# Модуль генерации контента с помощью ИИ

import openai
from typing import Dict, List
import json
from config import AI_API_KEY, AI_MODEL, CHANNEL_THEME, CHANNEL_TONE, MIN_ARTICLE_LENGTH, MAX_ARTICLE_LENGTH

# Инициализация клиента OpenAI (или другого провайдера)
client = openai.OpenAI(api_key=AI_API_KEY)

SYSTEM_PROMPT = f"""
Ты — профессиональный копирайтер для платформы Дзен. 
Твоя специализация: {CHANNEL_THEME}
Твой стиль общения: {CHANNEL_TONE}

ВАЖНЫЕ ПРАВИЛА:
1. Пиши живым, человеческим языком, без канцеляризмов и пафоса.
2. Избегай слов-маркеров ИИ: "в современном мире", "гармония", "место силы", "революционный", "невероятный".
3. Используй конкретные примеры, личные истории (вымышленные, но правдоподобные), цифры.
4. Структура статьи:
   - Цепляющий заголовок (без кликбейта, но интригующий)
   - Введение (2-3 предложения, обозначение проблемы)
   - Основная часть (разбивка на подзаголовки ЗАГЛАВНЫМИ БУКВАМИ)
   - Практические советы или выводы
   - Нативное завершение (без явных призывов к действию)
5. Длина текста: строго от {MIN_ARTICLE_LENGTH} до {MAX_ARTICLE_LENGTH} символов С ПРОБЕЛАМИ.
6. Не используй хэштеги, звёздочки для форматирования.
7. Заголовки внутри текста пиши ЗАГЛАВНЫМИ БУКВАМИ и отделяй пустой строкой.
8. Абзацы делай короткими (3-5 строк).

Формат ответа должен быть JSON:
{{
    "title": "Заголовок статьи",
    "content": "Полный текст статьи",
    "image_prompt": "Подробное описание изображения для генерации обложки (на английском)",
    "tags": ["тег1", "тег2", "тег3"]
}}
"""

def generate_article(news_item: Dict) -> Dict:
    """
    Генерирует статью на основе новости с помощью ИИ.
    
    Args:
        news_item: Словарь с информацией о новости
        
    Returns:
        Словарь с готовой статьёй (title, content, image_prompt, tags)
    """
    user_prompt = f"""
На основе этой новости создай уникальную статью для Дзена:

ЗАГОЛОВОК ОРИГИНАЛА: {news_item['title']}
ОПИСАНИЕ: {news_item['summary']}
КАТЕГОРИИ: {', '.join(news_item.get('categories', []))}
ССЫЛКА НА ИСТОЧНИК: {news_item['link']}

Требования:
- Переработай информацию, добавь контекст и практическую пользу для читателя.
- Статья должна быть уникальной, не копией оригинала.
- Учитывай интересы аудитории Дзена (практичность, жизненные ситуации).
- Верни ответ ТОЛЬКО в формате JSON без дополнительного текста.
"""

    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=4000,
            response_format={"type": "json_object"}
        )
        
        article_data = json.loads(response.choices[0].message.content)
        
        # Проверка длины текста
        content_length = len(article_data['content'])
        if content_length < MIN_ARTICLE_LENGTH or content_length > MAX_ARTICLE_LENGTH:
            print(f"Предупреждение: длина текста ({content_length}) вне диапазона [{MIN_ARTICLE_LENGTH}, {MAX_ARTICLE_LENGTH}]")
        
        return article_data
        
    except Exception as e:
        print(f"Ошибка при генерации статьи: {e}")
        return None

def generate_image_prompt(topic: str, style: str = "photorealistic") -> str:
    """
    Генерирует промпт для создания обложки статьи.
    
    Args:
        topic: Тема статьи
        style: Стиль изображения
        
    Returns:
        Промпт для генерации изображения
    """
    prompt = f"""
Создай детальный промпт для генерации обложки статьи на тему: {topic}
Стиль: {style}
Требования:
- Яркое, привлекательное изображение
- Хорошая читаемость на мобильных устройствах
- Без текста на изображении
- Формат 16:9
Верни только промпт на английском языке.
"""
    
    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=200
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Ошибка при генерации промпта для изображения: {e}")
        return f"High quality {style} image about {topic}, 16:9 aspect ratio, no text"

if __name__ == "__main__":
    # Тестирование модуля
    test_news = {
        'title': 'Новый ИИ-помощник меняет правила игры',
        'summary': 'Компания X представила революционного ИИ-ассистента, который умеет...',
        'categories': ['Technology', 'AI'],
        'link': 'https://example.com/news'
    }
    
    article = generate_article(test_news)
    if article:
        print(f"Заголовок: {article['title']}")
        print(f"\nТекст (первые 200 символов): {article['content'][:200]}...")
        print(f"\nПромпт для изображения: {article['image_prompt']}")
        print(f"\nТеги: {article['tags']}")