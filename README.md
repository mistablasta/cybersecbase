# Cyber Security Base 2026 / Introduction to Cyber Security: MOOC, Course Project

Django super simple notes app that contains 5 security flaws (OWASP Top 10, 2021 list). The fixes are commented out.

## Setup

1. Create and activate a virtual environment:

2. Install dependencies (you should use pip to install Django into the virtual environment, not via requirements.txt, the package in requirements.txt contains multiple CVE's):

   ```bash
   pip install -r requirements.txt
   ```

3. Set up database:

   ```bash
   python manage.py migrate
   ```

4. Start the server:

   ```bash
   python manage.py runserver
   ```

The app is available at `http://127.0.0.1:8000/`.
