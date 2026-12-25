# Render Task Manager

A small Flask + PostgreSQL task manager for learning deployment on Render.

## Deploy on Render

1. Upload the contents of this project to your GitHub repository, keeping `index.html` inside the `templates` folder.
2. In Render, create a **Web Service** linked to the repository.
3. Choose **Python 3** and the **Free** instance type.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Add an environment variable named `DATABASE_URL` containing the **Internal Database URL** from your Render PostgreSQL instance. Keep both services in the same region.
7. Deploy and open the `onrender.com` URL.

The `tasks` table is created automatically when the application starts. Do not commit database credentials to GitHub.

## Notes

This demo has no authentication or CSRF protection. Do not use it for sensitive data or production. Free PostgreSQL instances have expiration limits; review your Render dashboard and free-tier terms.
