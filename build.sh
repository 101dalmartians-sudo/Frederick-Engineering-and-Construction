#!/usr/bin/env bash

pip install -r requirements.txt

# Ensure the media directory exists on the Render Persistent Disk before collectstatic/migrate run.
if [ -d "/data" ]; then
    mkdir -p /data/media
fi

python manage.py collectstatic --noinput

python manage.py migrate
