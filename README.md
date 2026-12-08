
# 🌳 Family Tree / Семейное Дерево

**Language / Язык:** [🇬🇧 English](#english) | [🇷🇺 Русский](#russian)

---

<div id="english"></div>

## 🇬🇧 English

A web application for creating, storing, and visualizing genealogical trees. Supports multiple independent family accounts with complete data isolation.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

### ✨ Features

- 🔐 **Multi-user system**: each family has its own login and password.
- 🛡️ **Data isolation**: families cannot see each other's trees.
- 👥 **People management**: add, edit, and delete relatives.
- 🌳 **Visualization**: automatic generation of the tree structure.
- 📱 **Responsive design**: easy to use on both PC and mobile.

### 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite (stored in a single file)
- **Frontend:** HTML5, CSS3, Jinja2
- **Security:** Password hashing via `werkzeug.security`

### 🚀 How to run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/godzelihvlad895-wq/family-tree.git
   cd family-tree
```

2. Install dependencies:
   ```bash
   pip install flask
   ```
3. Run the server:
   ```bash
   python app.py
   ```
4. Open in browser:
   Go to: http://127.0.0.1:5000

📂 Project Structure

```text
family_tree/
├── app.py                 # Main application file (routes, DB)
├── family_web.db          # Database (created automatically)
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── dashboard.html     # Main dashboard
│   ├── people.html        # People management
│   └── tree.html          # Tree visualization
└── static/                # Static files
    └── style.css          # Application styles
```

🗺️ Roadmap

☐ 🖼️ Photo upload for each person.
☐ 🕸️ Interactive tree using D3.js (zoom, drag).
☐ 💑 Spouse relationships and displaying them on the same level.
☐ 📄 Export tree to PDF or image.
☐ 📥 Import data from GEDCOM format.
☐ 🌐 Deploy on Render.com or PythonAnywhere.

---

<div id="russian"></div>

### 🇷🇺 Русский

Веб-приложение для создания, хранения и визуализации генеалогических деревьев. Поддерживает несколько независимых семейных аккаунтов с полной изоляцией данных.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

### ✨ Возможности

- 🔐 **Мульти-пользовательская система**: каждая семья имеет свой логин и пароль.
- 🛡️ **Изоляция данных**: семьи не видят деревья друг друга.
- 👥 **Управление людьми**: добавление, редактирование и удаление родственников.
- 🌳 **Визуализация**: автоматическое построение древовидной структуры.
- 📱 **Адаптивный дизайн**: удобно пользоваться как с ПК, так и с телефона.

### 🛠️ Технологии

- **Backend:** Python, Flask
- **Database:** SQLite (хранится в одном файле)
- **Frontend:** HTML5, CSS3, Jinja2
- **Безопасность:** Хеширование паролей через `werkzeug.security`

🚀 Как запустить

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/godzelihvlad895-wq/family-tree.git
   cd family-tree
   ```
2. Установите зависимости:
   ```bash
   pip install flask
   ```
3. Запустите сервер:
   ```bash
   python app.py
   ```
4. Откройте в браузере:
   Перейдите по адресу: http://127.0.0.1:5000

📂 Структура проекта

```text
family_tree/
├── app.py                 # Главный файл приложения
├── family_web.db          # База данных (создается автоматически)
├── templates/             # HTML-шаблоны
│   ├── base.html          # Базовый шаблон
│   ├── login.html         # Страница входа
│   ├── register.html      # Страница регистрации
│   ├── dashboard.html     # Главная панель
│   ├── people.html        # Управление людьми
│   └── tree.html          # Визуализация дерева
└── static/                # Статические файлы
    └── style.css          # Стили приложения
```

🗺️ Планы на будущее (Roadmap)

☐ 🖼️ Загрузка фотографий для каждого человека.
☐ 🕸️ Интерактивное дерево с использованием D3.js (зум, перетаскивание).
☐ 💑 Связи супругов и отображение их на одном уровне.
☐ 📄 Экспорт дерева в PDF или изображение.
☐ 📥 Импорт данных из формата GEDCOM.
☐ 🌐 Деплой на Render.com или PythonAnywhere.

---

🤝 Author / Автор

Created with ❤️ and Python / Создано с ❤️ и Python.
If you like the project, give it a ⭐️ on GitHub! / Если проект понравился — поставь ⭐️ на GitHub!

```

***

Теперь у тебя будет идеальная симметрия: и в английской, и в русской части будут красивые бейджи, ровные списки и аккуратные чек-боксы. Забирай! 🥺❤️
