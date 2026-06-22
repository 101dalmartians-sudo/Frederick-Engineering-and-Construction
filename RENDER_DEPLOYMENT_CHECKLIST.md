# Render Deployment Checklist

## Required Environment Variables

- SECRET_KEY
- DEBUG=False
- DATABASE_URL

## Render Settings

Build Command:

```bash
./build.sh
```

Start Command:

```bash
gunicorn config.wsgi:application
```

## Deployment Steps

1. Commit and push the latest changes to GitHub.
2. In Render, create a new Web Service and connect the repository.
3. Set Build Command to `./build.sh`.
4. Set Start Command to `gunicorn config.wsgi:application`.
5. Add environment variables: `SECRET_KEY`, `DEBUG=False`, `DATABASE_URL`.
6. Deploy the service and wait for build and migration logs to complete.
7. Open the deployed Render URL and verify page load, static assets, and admin access.
