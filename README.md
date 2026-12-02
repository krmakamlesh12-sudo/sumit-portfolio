# Sumit Vishwakarma — Django Developer Portfolio

A responsive, dark cinematic portfolio built with Django, HTML, CSS and vanilla JavaScript.

## 1. Requirements
- Python 3.10+
- pip
- A terminal / PowerShell

## 2. Open the project
Extract `sumit_portfolio.zip`, then open the extracted `sumit_portfolio` folder in VS Code.

## 3. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Install Django

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Create database tables

```powershell
python manage.py makemigrations
python manage.py migrate
```

## 6. Start the development server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 7. Optional: Django admin

```powershell
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/ to view submitted contact messages.

## 8. Personalize the portfolio
- Add your portrait (for example, `profile.jpg`) inside `static/images/`, then change the hero image path in `templates/portfolio/home.html` from `images/profile-placeholder.svg` to `images/profile.jpg`.
- Update project descriptions, GitHub links and demo links in `templates/portfolio/home.html`.
- Replace the sample social links with your real profiles.
- Edit the About and Education copy to match your actual experience.

## Contact form
The contact form uses Django POST + CSRF protection and stores messages in SQLite (`db.sqlite3`) through the `ContactMessage` model. It does not pretend to send email. To add email delivery later, configure SMTP in `portfolio_project/settings.py` and send mail from `portfolio/views.py`.

## Notes
- The included project cards are editable sample entries. Replace them with your real projects.
- The portfolio is a single-page site; navigation links scroll to real section IDs.
- This is a local development setup. Before deployment, set a strong `SECRET_KEY`, `DEBUG = False`, configure `ALLOWED_HOSTS`, HTTPS, static-file hosting and production email settings.
