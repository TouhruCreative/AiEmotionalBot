# AiEmotionalBot 🤖🧠

**AiEmotionalBot** — это интеллектуальный ассистент на базе больших языковых моделей (LLM), разработанный в рамках производственной практики. Бот предназначен для повседневной поддержки и анализа данных с упором на информационную безопасность и этичное использование ИИ.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/OS-Linux-orange?logo=linux)](https://www.linux.org/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-blue?logo=docker)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 🌟 Основные возможности
- **Интеллектуальный диалог:** Поддержка контекста беседы и глубокое понимание запросов пользователя.
- **RAG (Retrieval-Augmented Generation):** Возможность работы с локальными базами знаний (текстовые документы, регламенты).
- **Long-term Memory:** Тестирование на удержание долгосрочного контекста (более 20+ реплик).
- **Safety Engine:** Встроенные механизмы защиты, предотвращающие выдачу медицинских диагнозов и опасных рекомендаций.


## 🛠 Технологический стек
- **Язык:** Python 3.10+
- **Интерфейс:** [Aiogram 3.x](https://docs.aiogram.dev/) (Асинхронный фреймворк для Telegram Bot API)
- **ИИ-Ядро:** OpenAI API / LangChain
- **База данных/Контекст:** Pandas, Векторные хранилища (в планах)
- **Инфраструктура:** Linux (Ubuntu/Debian), Docker, `python-dotenv`

## 🚀 Быстрый старт (Linux)

### 1. Клонирование репозитория
```bash
git clone https://github.com/TouhruCreative/AiEmotionalBot.git
cd AiEmotionalBot
```

### 2. Настройка окружения
Создайте файл `.env` в корневой папке:
```bash
touch .env
```
Добавьте в него ваши ключи:
```env
BOT_TOKEN=ваш_токен_телеграм_бота
OPENAI_API_KEY=ваш_ключ_openai
ADMIN_ID=ваш_telegram_id
```

### 3. Запуск через Docker (Рекомендуется)
```bash
docker build -t ai-emotional-bot .
docker run -d --env-file .env --name emotional-bot-container ai-emotional-bot
```

### 4. Ручной запуск (Local venv)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Планы по развитию
- [ ] Добавление поддержки PostgreSQL для хранения истории переписки.
- [ ] Реализация системы мониторинга логов через Grafana.

---

**Разработчик:** [Шотт Алексей Петрович](https://github.com/TouhruCreative)  
**Год:** 2026

---
