# Главный скрипт автоматизации публикаций в Дзен

import schedule
import time
import logging
from datetime import datetime
from typing import List, Dict
import json

from config import (
    RSS_FEEDS, POSTS_PER_DAY, PUBLISH_TIMES, 
    CHANNEL_THEME, DZEN_API_KEY, DZEN_CHANNEL_ID
)
from news_fetcher import fetch_news, filter_relevant_articles
from content_generator import generate_article
from dzen_publisher import DzenPublisher

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dzen_bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class DzenAutomationBot:
    """Основной класс бота для автоматизации публикаций в Дзен"""
    
    def __init__(self):
        self.publisher = DzenPublisher(DZEN_API_KEY, DZEN_CHANNEL_ID)
        self.processed_articles = set()  # ID уже обработанных статей
        
    def load_processed_articles(self, filename: str = 'processed_articles.json'):
        """Загружает ID уже опубликованных статей из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.processed_articles = set(data.get('ids', []))
            logger.info(f"Загружено {len(self.processed_articles)} ID обработанных статей")
        except FileNotFoundError:
            logger.info("Файл обработанных статей не найден, начинаем с нуля")
        except Exception as e:
            logger.error(f"Ошибка при загрузке файла: {e}")
    
    def save_processed_articles(self, filename: str = 'processed_articles.json'):
        """Сохраняет ID опубликованных статей в файл"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({'ids': list(self.processed_articles)}, f, ensure_ascii=False, indent=2)
            logger.info(f"Сохранено {len(self.processed_articles)} ID обработанных статей")
        except Exception as e:
            logger.error(f"Ошибка при сохранении файла: {e}")
    
    def create_and_publish_article(self) -> bool:
        """Создаёт и публикует одну статью"""
        try:
            # Шаг 1: Сбор новостей
            logger.info("Сбор новостей из RSS-лент...")
            news_items = fetch_news(RSS_FEEDS, max_articles=10)
            
            if not news_items:
                logger.warning("Новости не найдены")
                return False
            
            # Фильтрация уже обработанных
            fresh_news = [n for n in news_items if n['id'] not in self.processed_articles]
            
            if not fresh_news:
                logger.info("Все найденные новости уже обработаны")
                return False
            
            # Шаг 2: Выбор лучшей новости
            selected_news = fresh_news[0]  # Берём самую свежую
            logger.info(f"Выбрана тема: {selected_news['title']}")
            
            # Шаг 3: Генерация статьи
            logger.info("Генерация статьи с помощью ИИ...")
            article = generate_article(selected_news)
            
            if not article:
                logger.error("Не удалось сгенерировать статью")
                return False
            
            logger.info(f"Статья сгенерирована: {article['title']}")
            logger.info(f"Длина текста: {len(article['content'])} символов")
            
            # Шаг 4: Публикация в Дзен
            logger.info("Публикация статьи в Дзен...")
            result = self.publisher.publish_article(
                title=article['title'],
                content=article['content'],
                tags=article.get('tags', []),
                image_url=None  # Можно добавить генерацию и загрузку изображения
            )
            
            if result['success']:
                # Добавляем ID новости в обработанные
                self.processed_articles.add(selected_news['id'])
                self.save_processed_articles()
                logger.info("Статья успешно опубликована!")
                return True
            else:
                logger.error(f"Ошибка публикации: {result['error']}")
                return False
                
        except Exception as e:
            logger.error(f"Критическая ошибка в процессе создания статьи: {e}", exc_info=True)
            return False
    
    def run_scheduled_task(self):
        """Запускается по расписанию для создания и публикации статьи"""
        logger.info("=" * 50)
        logger.info("Запуск запланированной задачи публикации")
        success = self.create_and_publish_article()
        if success:
            logger.info("Задача выполнена успешно")
        else:
            logger.warning("Задача выполнена с ошибками или без результата")
        logger.info("=" * 50)
    
    def setup_schedule(self):
        """Настраивает расписание публикаций"""
        logger.info(f"Настройка расписания: {POSTS_PER_DAY} публикаций в день")
        logger.info(f"Время публикаций: {', '.join(PUBLISH_TIMES)}")
        
        for time_str in PUBLISH_TIMES[:POSTS_PER_DAY]:
            schedule.every().day.at(time_str).do(self.run_scheduled_task)
            logger.info(f"Добавлена задача на {time_str}")
    
    def run_once(self):
        """Однократный запуск для тестирования"""
        logger.info("Однократный запуск бота...")
        self.load_processed_articles()
        self.create_and_publish_article()
    
    def run_continuous(self):
        """Непрерывный запуск с расписанием"""
        logger.info("Запуск бота в непрерывном режиме...")
        self.load_processed_articles()
        self.setup_schedule()
        
        logger.info("Бот запущен. Ожидание задач...")
        while True:
            schedule.run_pending()
            time.sleep(60)  # Проверка каждую минуту

def main():
    """Точка входа в приложение"""
    import sys
    
    bot = DzenAutomationBot()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--once':
        # Однократный запуск для теста
        bot.run_once()
    else:
        # Непрерывный режим
        bot.run_continuous()

if __name__ == "__main__":
    main()