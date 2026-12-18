#!/usr/bin/env bash
# Render build command (render.yaml). Runs on every deploy, before the new
# version receives traffic. Free plan has no pre-deploy step, so migrations run here.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py seed_demo --if-empty
