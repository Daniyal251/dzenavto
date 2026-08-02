import os
import feedparser
import requests
from datetime import datetime
from dotenv import load_dotenv

# Загрузка переменных окружения
load_dotenv()

class ZenAutoPoster:
    def __init__(self):
        self.dzen_token = os.getenv("DZEN_TOKEN")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.news_sources = [
            "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml",
            # Добавьте другие RSS ленты новостей
        ]
        self.topics = ["технологии", "искусственный интеллект", "наука"]

    def fetch_news(self):
        """Получает последние новости из RSS лент."""
        news_items = []
        for url in self.news_sources:
            try:
                feed = feedparser.parse(url)
                for entry in feed.entries[:5]:  # Берем топ-5 новостей
                    news_items.append({
                        "title": entry.title,
                        "link": entry.link,
                        "summary": entry.summary
                    })
            except Exception as e:
                print(f"Ошибка при получении новостей из {url}: {e}")
        return news_items

    def generate_content(self, news_item):
        """Генерирует уникальный пост на основе новости (заглушка для AI)."""
        # Здесь должен быть вызов LLM (например, GPT-4) для рерайта
        # Пример простой логики:
        title = f"🔥 Главное: {news_item['title']}"
        content = (
            f"{news_item['summary']}\n\n"
            f"Подробнее читайте в источнике: {news_item['link']}\n\n"
            f"#новости #технологии #дзен"
        )
        return title, content

    def generate_image(self, prompt):
        """Генерирует изображение (заглушка)."""
        # Здесь вызов DALL-E или Stable Diffusion
        print(f"Генерация изображения для: {prompt}")
        return "path_to_generated_image.jpg"

    def publish_to_dzen(self, title, content, image_path):
        """Публикует пост в Дзен через API."""
        if not self.dzen_token:
            print("❌ Токен Дзена не найден. Публикация невозможна.")
            return False

        # Эндпоинт API Дзена (примерный, нужно сверять с актуальной документацией)
        url = "https://dzen.ru/api/v1/articles" 
        headers = {
            "Authorization": f"Bearer {self.dzen_token}",
            "Content-Type": "multipart/form-data"
        }
        
        # Данные для отправки
        # Внимание: Реальный формат запроса нужно смотреть в документации API Дзена
        # Обычно это JSON + файл картинки
        data = {
            "title": title,
            "content": content,
            "type": "article" # или "post"
        }

        print(f"🚀 Попытка публикации: {title}")
        # В реальном проекте здесь будет requests.post(...)
        # response = requests.post(url, headers=headers, data=data, files={'image': open(image_path, 'rb')})
        
        # Имитация успеха
        print("✅ Пост успешно опубликован (симуляция)!")
        return True

    def run(self):
        """Основной цикл работы."""
        print("🔍 Поиск новостей...")
        news = self.fetch_news()
        
        if not news:
            print("Новости не найдены.")
            return

        for item in news:
            print(f"\nОбработка новости: {item['title']}")
            
            # 1. Генерация текста
            title, content = self.generate_content(item)
            
            # 2. Генерация картинки
            img_path = self.generate_image(item['title'])
            
            # 3. Публикация
            success = self.publish_to_dzen(title, content, img_path)
            
            if success:
                break  # Публикуем по одному посту за раз, чтобы не спамить

if __name__ == "__main__":
    bot = ZenAutoPoster()
    bot.run()
