# Модуль публикации в Дзен через официальное API

import requests
import json
from typing import Dict, Optional
from datetime import datetime
from config import DZEN_API_KEY, DZEN_CHANNEL_ID

class DzenPublisher:
    """Класс для работы с официальным API Дзена"""
    
    def __init__(self, api_key: str, channel_id: str):
        self.api_key = api_key
        self.channel_id = channel_id
        self.base_url = "https://api.dzen.ru/v1"  # Замените на актуальный URL API
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def publish_article(self, title: str, content: str, image_url: Optional[str] = None, 
                       tags: Optional[list] = None, scheduled_time: Optional[str] = None) -> Dict:
        """
        Публикует статью в Дзен.
        
        Args:
            title: Заголовок статьи
            content: Текст статьи
            image_url: URL изображения обложки (опционально)
            tags: Список тегов (опционально)
            scheduled_time: Время публикации в формате ISO 8601 (опционально)
            
        Returns:
            Словарь с результатом публикации
        """
        payload = {
            "channel_id": self.channel_id,
            "title": title,
            "content": content,
            "tags": tags or [],
            "type": "article"
        }
        
        if image_url:
            payload["cover_image"] = image_url
            
        if scheduled_time:
            payload["scheduled_at"] = scheduled_time
            payload["status"] = "scheduled"
        else:
            payload["status"] = "published"
        
        try:
            # Примечание: это пример структуры запроса
            # Реальный endpoint и формат могут отличаться в зависимости от документации API Дзена
            response = requests.post(
                f"{self.base_url}/articles",
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code in [200, 201]:
                result = response.json()
                print(f"Статья успешно опубликована! ID: {result.get('id')}")
                return {"success": True, "data": result}
            else:
                error_msg = f"Ошибка публикации: {response.status_code} - {response.text}"
                print(error_msg)
                return {"success": False, "error": error_msg}
                
        except requests.exceptions.RequestException as e:
            error_msg = f"Сетевая ошибка: {str(e)}"
            print(error_msg)
            return {"success": False, "error": error_msg}
        except Exception as e:
            error_msg = f"Неожиданная ошибка: {str(e)}"
            print(error_msg)
            return {"success": False, "error": error_msg}
    
    def upload_image(self, image_path: str) -> Optional[str]:
        """
        Загружает изображение на сервер Дзена и возвращает URL.
        
        Args:
            image_path: Путь к файлу изображения
            
        Returns:
            URL загруженного изображения или None при ошибке
        """
        try:
            with open(image_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(
                    f"{self.base_url}/upload",
                    headers={"Authorization": f"Bearer {self.api_key}"},
                    files=files,
                    timeout=60
                )
                
                if response.status_code == 200:
                    result = response.json()
                    url = result.get('url')
                    print(f"Изображение загружено: {url}")
                    return url
                else:
                    print(f"Ошибка загрузки изображения: {response.status_code}")
                    return None
                    
        except Exception as e:
            print(f"Ошибка при загрузке изображения: {e}")
            return None
    
    def get_channel_stats(self) -> Optional[Dict]:
        """Получает статистику канала"""
        try:
            response = requests.get(
                f"{self.base_url}/channels/{self.channel_id}/stats",
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Ошибка получения статистики: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"Ошибка при получении статистики: {e}")
            return None

# Пример использования
if __name__ == "__main__":
    # Тестирование (не будет работать без реальных ключей)
    publisher = DzenPublisher(DZEN_API_KEY, DZEN_CHANNEL_ID)
    
    # Пример публикации
    result = publisher.publish_article(
        title="Тестовая статья",
        content="Это тестовый контент для проверки работы API.",
        tags=["тест", "проверка"],
        image_url=None
    )
    
    if result["success"]:
        print("Публикация успешна!")
    else:
        print(f"Ошибка: {result['error']}")