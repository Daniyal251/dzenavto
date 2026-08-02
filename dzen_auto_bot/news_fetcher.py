# Модуль сбора новостей из RSS-лент

import feedparser
from datetime import datetime
from typing import List, Dict
import hashlib

def fetch_news(rss_feeds: List[str], max_articles: int = 10) -> List[Dict]:
    """
    Собирает последние новости из указанных RSS-лент.
    
    Args:
        rss_feeds: Список URL RSS-лент
        max_articles: Максимальное количество статей для возврата
        
    Returns:
        Список словарей с информацией о статьях
    """
    all_articles = []
    
    for feed_url in rss_feeds:
        try:
            feed = feedparser.parse(feed_url)
            
            for entry in feed.entries[:max_articles // len(rss_feeds) + 1]:
                # Создаем уникальный ID для статьи
                article_id = hashlib.md5(entry.link.encode()).hexdigest()
                
                article = {
                    'id': article_id,
                    'title': entry.title,
                    'link': entry.link,
                    'summary': entry.get('summary', ''),
                    'published': entry.get('published', datetime.now().isoformat()),
                    'source': feed.feed.get('title', 'Unknown'),
                    'categories': [tag.term for tag in entry.get('tags', [])]
                }
                all_articles.append(article)
                
        except Exception as e:
            print(f"Ошибка при сборе новостей из {feed_url}: {e}")
    
    # Сортируем по дате публикации (свежие сначала)
    all_articles.sort(key=lambda x: x['published'], reverse=True)
    
    return all_articles

def filter_relevant_articles(articles: List[Dict], keywords: List[str]) -> List[Dict]:
    """
    Фильтрует статьи по ключевым словам.
    
    Args:
        articles: Список статей
        keywords: Ключевые слова для фильтрации
        
    Returns:
        Отфильтрованный список статей
    """
    filtered = []
    for article in articles:
        text = f"{article['title']} {article['summary']} {' '.join(article['categories'])}".lower()
        if any(keyword.lower() in text for keyword in keywords):
            filtered.append(article)
    
    return filtered

if __name__ == "__main__":
    # Тестирование модуля
    from config import RSS_FEEDS
    
    news = fetch_news(RSS_FEEDS, max_articles=5)
    print(f"Найдено статей: {len(news)}")
    for article in news[:3]:
        print(f"\nЗаголовок: {article['title']}")
        print(f"Источник: {article['source']}")
        print(f"Ссылка: {article['link']}")