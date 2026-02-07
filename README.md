PulseTalk 🗨️

PulseTalk is a real-time web chat application built with Django. Users can register, log in, and chat with other users instantly. The app features a clean, modern UI and tracks user online status.

Features ✨

✅ User Registration & Login
Users can register with email and password and log in to access the chat.

✅ Username Support
Each user can have a username displayed in chat instead of their email.

✅ Real-Time Chat
Send and receive messages in real-time.

✅ Online/Offline Status
See which users are currently online.

✅ Responsive UI
Modern sidebar + chat area layout with clear message distinction.

Tech Stack 🛠️

Backend: Django 6

 Database: SQLite (default; can switch to PostgreSQL)

 Frontend: HTML, CSS, JavaScript

 Authentication: Django's built-in auth system

Installation 💻

Clone the repository:
```bash
git clone https://github.com/yourusername/PulseTalk.git
cd PulseTalk
```

Create and activate a virtual environment:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
```
Install dependencies:

 pip install -r requirements.txt


Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create a superuser (optional, for admin):

```bash
python manage.py createsuperuser
```

Run the server:
```bash
python manage.py runserver
```

Visit the app:
```bash
Open http://127.0.0.1:8000
```
in your browser.

Usage 🚀

Register a new account with your email and username.

Log in using your credentials.

Select a user from the sidebar to start chatting.

Send messages in real-time and see online/offline status.
