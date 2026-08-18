# Render Deployment Checklist

## Required Environment Variables

- SECRET_KEY
- DEBUG=False
- DATABASE_URL (provided by the Render PostgreSQL instance)

`RENDER` is set automatically by Render and is used to switch `MEDIA_ROOT` to the Persistent Disk; no action needed unless verifying manually.

## Required Persistent Disk

- Add a Persistent Disk to the Web Service.
- Mount path: `/data`
- Uploaded media is stored under `/data/media` and survives deploys/restarts.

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
3. Add a PostgreSQL instance and copy its Internal Database URL into `DATABASE_URL`.
4. Add a Persistent Disk mounted at `/data`.
5. Set Build Command to `./build.sh`.
6. Set Start Command to `gunicorn config.wsgi:application`.
7. Add environment variables: `SECRET_KEY`, `DEBUG=False`, `DATABASE_URL`.
8. Deploy the service and wait for build and migration logs to complete.
9. Open the deployed Render URL and verify page load, static assets, uploaded media, and admin access.

