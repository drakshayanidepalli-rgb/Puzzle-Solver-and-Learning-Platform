# Puzzle Solver and Learning Platform

## Windows commands
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_levels
python manage.py createsuperuser
python manage.py runserver
```
Open **http://127.0.0.1:8000/**.

### Player login
Register once. Registration automatically logs the player in. Later, Player Login accepts either the registered username or registered email plus the same password. Passwords are stored using Django's password hashing.

### Admin login
Create the administrator with `python manage.py createsuperuser`, then use **Admin Login**. No admin password is hard-coded.

### Included
Home page, lavender theme, custom puzzle logo, player dashboard, player registration/login, admin login/dashboard, four sequentially unlocked playable levels, timer, hints, score, progress, history, real BFS/A* solver, Manhattan Distance, visualization, and role protection.
