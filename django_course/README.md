# Online course assessment

This is a standalone Django project. It defines courses, lessons, exam questions,
choices, and per-user submissions.

The project files were created without installing packages or changing the
machine's Python environment. Django must be available in an isolated
environment before the project can run. The required dependency is listed in
`requirements.txt`.

From this directory, run the usual Django setup commands:

```text
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Use `/admin/` to create courses, lessons, questions, and choices. Sign in at
`/accounts/login/`, then open `/` to view courses and submit lesson exams.
Configure `DJANGO_SECRET_KEY` and disable debug mode before deploying.
