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
- 👥 **Full CRUD**: Add, edit, and delete relatives with parent selection.
- 🔔 **Flash Messages**: instant feedback on actions (success/errors).
- 🌳 **Tree visualization**: automatic generation of the tree structure.
- 📱 **Responsive design**: easy to use on both PC and mobile.
- 🎨 **Modern UI**: Glassmorphism style with gradients and animations.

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

2. **Install dependencies:**
```bash
   pip install flask
```

3. **Run the server:**
```bash
   python app.py
```

4. **Open in browser:**
   Go to: http://127.0.0.1:5000

### 📂 Project Structure

```text
family-tree/
├── app.py                 # Main application file (routes, DB logic)
├── family_web.db          # Database (created automatically, add to .gitignore!)
├── .gitignore             # Don't commit the database
├── README.md              # This file
├── templates/             # HTML templates
│   ├── base.html          # Base template (layout)
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── dashboard.html     # Main dashboard with stats
│   ├── people.html        # People list with edit/delete buttons
│   ├── add_person.html    # Add new person form (with parent selection)
│   ├── edit_person.html   # Edit person form
│   └── tree.html          # Tree visualization
└── static/                # Static files
    └── style.css          # Application styles (Glassmorphism)
```

### 🗺️ Roadmap

- ☐ 🖼️ Photo upload for each person.
- ☐ 🕸️ Interactive tree using D3.js (zoom, drag).
- ☐ 💑 Spouse relationships and displaying them on the same level.
- ☐ 📄 Export tree to PDF or image.
- ☐ 📥 Import data from GEDCOM format.
- ☐ 🌐 Deploy on Render.com or PythonAnywhere.
- ☐ 🧪 Unit tests with pytest.

---

<div id="russian"></div>

## 🇷🇺 Русский

Веб-приложение для создания, хранения и визуализации генеалогических деревьев. Поддерживает несколько независимых семейных аккаунтов с полной изоляцией данных.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3+-black?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

### ✨ Возможности

- 🔐 **Мульти-пользовательская система**: каждая семья имеет свой логин и пароль.
- 🛡️ **Изоляция данных**: семьи не видят деревья друг друга.
- 👥 **Полный CRUD**: добавление, редактирование и удаление родственников с выбором родителей.
- 🔔 **Уведомления**: мгновенная обратная связь об успехе или ошибках.
- 🌳 **Визуализация**: автоматическое построение древовидной структуры.
- 📱 **Адаптивный дизайн**: удобно пользоваться как с ПК, так и с телефона.
- 🎨 **Современный UI**: стиль Glassmorphism с градиентами и анимациями.

### 🛠️ Технологии

- **Backend:** Python, Flask
- **Database:** SQLite (хранится в одном файле)
- **Frontend:** HTML5, CSS3, Jinja2
- **Безопасность:** Хеширование паролей через `werkzeug.security`

### 🚀 Как запустить

1. **Клонируйте репозиторий:**
```bash
   git clone https://github.com/godzelihvlad895-wq/family-tree.git
   cd family-tree
```

2. **Установите зависимости:**
```bash
   pip install flask
```

3. **Запустите сервер:**
```bash
   python app.py
```

4. **Откройте в браузере:**
   Перейдите по адресу: http://127.0.0.1:5000

### 📂 Структура проекта

```text
family-tree/
├── app.py                 # Главный файл приложения (маршруты, БД)
├── family_web.db          # База данных (создается автоматически, добавьте в .gitignore!)
├── .gitignore             # Не коммитьте базу данных
├── README.md              # Этот файл
├── templates/             # HTML-шаблоны
│   ├── base.html          # Базовый шаблон (layout)
│   ├── login.html         # Страница входа
│   ├── register.html      # Страница регистрации
│   ├── dashboard.html     # Главная панель со статистикой
│   ├── people.html        # Список людей с кнопками редактирования/удаления
│   ├── add_person.html    # Форма добавления (с выбором родителя)
│   ├── edit_person.html   # Форма редактирования
│   └── tree.html          # Визуализация дерева
└── static/                # Статические файлы
    └── style.css          # Стили приложения (Glassmorphism)
```

### 🗺️ Планы на будущее (Roadmap)

- ☐ 🖼️ Загрузка фотографий для каждого человека.
- ☐ 🕸️ Интерактивное дерево с использованием D3.js (зум, перетаскивание).
- ☐ 💑 Связи супругов и отображение их на одном уровне.
- ☐ 📄 Экспорт дерева в PDF или изображение.
- ☐ 📥 Импорт данных из формата GEDCOM.
- ☐ 🌐 Деплой на Render.com или PythonAnywhere.
- ☐ 🧪 Юнит-тесты с pytest.

---

### 📄 License / Лицензия

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

Этот проект распространяется под лицензией MIT. Подробности в файле [LICENSE](LICENSE).

### 🤝 Contributing / Как помочь

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

Пулл-реквесты приветствуются! Для крупных изменений сначала открой issue, чтобы обсудить.

---

Made with ❤️ by [godzelihvlad895-wq](https://github.com/godzelihvlad895-wq)