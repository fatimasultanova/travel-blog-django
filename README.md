# Travel Blog (Django)

Django Practical Assignment - Modern Programming Languages, Group 845i

- **Author:** Sultanova Fatimə Anar
- **Instructor:** Elvin Qurbanov
- **Project:** `blog`
- **Application:** `blogApp`

A small travel blog built with Django. It uses function-based views, URL routing with `include()`, template inheritance and static files. No database, authentication or CRUD is used.

## Requirements

- Python 3.12
- Django 6.1.4 (see `requirements.txt`)

## Setup (Windows, PowerShell)

1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate it:
   ```
   venv\Scripts\activate
   ```
   If PowerShell says that running scripts is disabled, run this once and activate again:
   ```
   Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Check the installed Django version:
   ```
   python -m django --version
   ```

5. Run the development server:
   ```
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/ in your browser.

> Django may print a warning about unapplied migrations. It can be ignored, because this project does not use a database.

## Routes

| URL | View | Description |
|-----|------|-------------|
| `/status/` | `status` | Plain text `HttpResponse`: "Travel blog is online" |
| `/` | `home` | Home page introducing the blog |
| `/destinations/` | `destinations` | Three destination cards (country, attraction, travel season) |
| `/travel-tips/` | `travel_tips` | Three practical travel tips |

## Project structure

```
travel_blog/
├── blog/                      project settings and root URL configuration
├── blogApp/
│   ├── static/blogApp/css/
│   │   └── style.css          app styles (teal and sand, cards with left accent border)
│   ├── templates/blogApp/
│   │   ├── home.html
│   │   ├── destinations.html
│   │   └── travel_tips.html
│   ├── urls.py                app URL routes
│   └── views.py               views
├── static/css/
│   └── global.css             shared typography and layout
├── templates/
│   └── base.html              global layout: header, navigation, content block, footer
├── manage.py
├── requirements.txt
└── README.md
```

## How it works

- **URL routing:** `blog/urls.py` connects the app with `include('blogApp.urls')`. Then `blogApp/urls.py` maps each path to a view in `views.py`.
- **Template inheritance:** all three app templates use `{% extends "base.html" %}` and fill the `content` block. The global `base.html` provides the header, navigation and footer.
- **Static files:** the global `static/` folder is registered with `STATICFILES_DIRS` in `settings.py`. The app has its own static folder, `blogApp/static/blogApp/`, which Django finds automatically because `blogApp` is in `INSTALLED_APPS`.
- **Responsive layout:** destination cards stack vertically on screens narrower than 700px.