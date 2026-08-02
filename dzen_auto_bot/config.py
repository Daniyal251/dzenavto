# Конфигурация проекта

# API ключи (получите их в личном кабинете разработчика Дзен и у провайдера ИИ)
DZEN_API_KEY = "your_dzen_api_key"
DZEN_CHANNEL_ID = "your_channel_id"  # ID вашего канала в Дзен

# Настройки ИИ для генерации контента
AI_API_KEY = "your_ai_api_key"  # Ключ от OpenAI, Anthropic или другого провайдера
AI_MODEL = "gpt-4o"  # Или другая модель

# RSS ленты для сбора новостей (можно добавить свои)
RSS_FEEDS = [
    "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml",
    "https://feeds.bbci.co.uk/news/technology/rss.xml",
    # Добавьте другие источники
]

# Настройки публикации
POSTS_PER_DAY = 3
PUBLISH_TIMES = ["09:00", "13:00", "18:00"]  # Время публикации в формате ЧЧ:ММ

# Параметры контента
MIN_ARTICLE_LENGTH = 3300
MAX_ARTICLE_LENGTH = 3800
IMAGE_WIDTH = 1280
IMAGE_HEIGHT = 720

# Тема канала (для контекста ИИ)
CHANNEL_THEME = "Технологии для жизни: обзоры гаджетов, лайфхаки, цифровая безопасность"
CHANNEL_TONE = "Дружелюбный, экспертный, без пафоса, с элементами юмора"