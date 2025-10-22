#!/bin/bash

# Create virtual environment

python -m venv .venv-win
source .venv-win/Scripts/activate

# Install dependencies

pip install -r requirements.txt

# Create database

createdb -U postgres -O postgres blog_db
psql -U postgres -d blog_db -c "CREATE USER blog_user WITH PASSWORD 'postgres';"

# Initialize Reflex

reflex db init

# Run migrations

reflex db migrate

# Start application

reflex run
