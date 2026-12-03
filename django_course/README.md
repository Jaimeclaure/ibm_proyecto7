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
The result page shows the submitted answers and marks scores of 70% or higher
as passing.

For a disposable Google Colab setup with the seeded practice exam and
automatically generated assessment screenshots, open
`colab_course_assessment.ipynb`. It installs dependencies only in the Colab
runtime and does not change the local Python installation.
Configure `DJANGO_SECRET_KEY` and disable debug mode before deploying.
