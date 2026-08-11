# Django Todo App

A simple Todo application built with **Django** and **Django REST Framework (DRF)**.

This project provides a web interface for managing todos as well as a RESTful API for working with todo items.

## Features

* Create, read, update, and delete Todo items
* Django-based web interface
* REST API with Django REST Framework
* API serializers and versioned API structure
* SQLite database for local development
* Docker and Docker Compose support
* Static files support

## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite
* Docker
* Docker Compose

## Project Structure

```text
todo/
├── core/
│   ├── core/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── todo/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── serializers.py
│   │   │       ├── urls.py
│   │   │       └── views.py
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   ├── templates/
│   └── manage.py
│
├── static/
├── docker-compose.yml
├── dockerfile
├── requirements.txt
└── .gitignore
```

## Running with Docker Compose

Make sure Docker and Docker Compose are installed on your system.

Clone the repository:

```bash
git clone https://github.com/niushashv/django-todo-app.git
cd django-todo-app
```

Build and start the containers:

```bash
docker compose up --build
```

After the containers are running, open the application in your browser using the port configured in `docker-compose.yml`.

To stop the containers:

```bash
docker compose down
```

## API

The project provides a versioned REST API under:

```text
/api/v1/
```

The API supports operations for managing Todo items through Django REST Framework.

## Local Development

To run the project without Docker:

```bash
cd core
python manage.py migrate
python manage.py runserver
```

The development server will be available at:

```text
http://127.0.0.1:8000/
```

## Authentication

This project does **not** currently use JWT authentication.

## License

This project is for educational and portfolio purposes.
