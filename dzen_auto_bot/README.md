# Автоматизация публикаций в Дзен

Полнофункциональная система для автоматического сбора новостей, генерации статей с помощью ИИ и публикации в Дзен через официальное API.

## Возможности

- 📰 **Сбор новостей** из RSS-лент (настраиваемые источники)
- 🤖 **Генерация статей** с помощью ИИ (OpenAI GPT-4 или другие модели)
- ✍️ **Уникальный контент** в заданном стиле и тоне
- 📏 **Контроль длины** текста (3300-3800 символов)
- ⏰ **Расписание публикаций** (до 3 раз в день)
- 📊 **Логирование** всех действий
- 💾 **Сохранение истории** опубликованных статей

## Структура проекта

```
dzen_auto_bot/
├── config.py           # Конфигурация проекта
├── news_fetcher.py     # Модуль сбора новостей из RSS
├── content_generator.py # Генерация статей с помощью ИИ
├── dzen_publisher.py   # Публикация через API Дзена
├── main.py             # Главный скрипт запуска
├── requirements.txt    # Зависимости Python
├── .env.example        # Шаблон переменных окружения
└── README.md           # Этот файл
```

## Установка

### 1. Клонирование и подготовка

```bash
cd dzen_auto_bot
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка переменных окружения

```bash
cp .env.example .env
```

Откройте файл `.env` и заполните своими данными:

- `DZEN_API_KEY` — API ключ из личного кабинета разработчика Дзен
- `DZEN_CHANNEL_ID` — ID вашего канала в Дзен
- `AI_API_KEY` — API ключ от OpenAI (или другого провайдера ИИ)

### 4. Настройка конфигурации

Откройте `config.py` и настройте под себя:

- `RSS_FEEDS` — добавьте нужные RSS-ленты
- `CHANNEL_THEME` — тема вашего канала
- `CHANNEL_TONE` — стиль общения
- `POSTS_PER_DAY` — количество публикаций в день
- `PUBLISH_TIMES` — время публикаций

## Запуск

### Тестовый запуск (одна статья)

```bash
python main.py --once
```

### Постоянный режим (по расписанию)

```bash
python main.py
```

Бот будет работать в фоновом режиме и публиковать статьи по расписанию.

## Развёртывание на сервере (VPS)

### 1. Подготовка сервера

```bash
# Установка Python и pip
sudo apt update
sudo apt install python3 python3-pip -y

# Создание пользователя для бота
sudo adduser dzenbot
sudo usermod -aG sudo dzenbot
```

### 2. Загрузка проекта

```bash
git clone <ваш_репозиторий> /home/dzenbot/dzen_auto_bot
cd /home/dzenbot/dzen_auto_bot
```

### 3. Установка зависимостей

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Настройка systemd сервиса

Создайте файл `/etc/systemd/system/dzen-bot.service`:

```ini
[Unit]
Description=Dzen Automation Bot
After=network.target

[Service]
Type=simple
User=dzenbot
WorkingDirectory=/home/dzenbot/dzen_auto_bot
Environment="PATH=/home/dzenbot/dzen_auto_bot/venv/bin"
ExecStart=/home/dzenbot/dzen_auto_bot/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 5. Запуск сервиса

```bash
sudo systemctl daemon-reload
sudo systemctl enable dzen-bot
sudo systemctl start dzen-bot
sudo systemctl status dzen-bot
```

### 6. Просмотр логов

```bash
tail -f /home/dzenbot/dzen_auto_bot/dzen_bot.log
```

## Настройка Cron (альтернатива systemd)

```bash
crontab -e
```

Добавьте строки для запуска в нужное время:

```
0 9 * * * cd /home/dzenbot/dzen_auto_bot && ./venv/bin/python main.py --once
0 13 * * * cd /home/dzenbot/dzen_auto_bot && ./venv/bin/python main.py --once
0 18 * * * cd /home/dzenbot/dzen_auto_bot && ./venv/bin/python main.py --once
```

## Важные замечания

### API Дзена

Убедитесь, что у вас есть доступ к официальному API Дзена:
- Зарегистрируйтесь как разработчик на platform.dzen.ru
- Получите API ключ в личном кабинете
- Изучите документацию API для актуальных endpoint'ов

Если структура API изменилась, обновите `dzen_publisher.py` согласно документации.

### Качество контента

- ИИ генерирует уникальный контент, но рекомендуется периодическая ручная проверка
- Настройте промпты в `content_generator.py` под вашу аудиторию
- Добавляйте свои RSS-источники для релевантных тем

### Лимиты и ограничения

- Не публикуйте слишком часто (оптимально 2-3 статьи в день)
- Следите за реакцией аудитории и корректируйте стратегию
- Избегайте дублирования контента

## Логи

Все действия бота записываются в файл `dzen_bot.log`:

```bash
# Просмотр последних строк
tail -n 50 dzen_bot.log

# Поиск ошибок
grep ERROR dzen_bot.log
```

## Обновление обработанных статей

Файл `processed_articles.json` хранит ID уже опубликованных статей. При необходимости можно очистить:

```bash
rm processed_articles.json
```

## Troubleshooting

### Ошибка API Дзена

Проверьте:
- Актуальность API ключа
- Правильность channel_id
- Соответствие структуры запроса документации API

### Ошибка генерации ИИ

Проверьте:
- Действительность AI_API_KEY
- Баланс счёта в OpenAI
- Доступность модели

### Бот не публикует статьи

Проверьте логи и убедитесь:
- Есть ли новые новости в RSS
- Не исчерпан ли лимит публикаций
- Правильно ли настроено расписание

## Лицензия

Используйте на свой страх и риск. Соблюдайте правила платформы Дзен.

## Поддержка

При возникновении проблем:
1. Проверьте логи
2. Убедитесь в правильности настроек
3. Сверьтесь с документацией API Дзена
