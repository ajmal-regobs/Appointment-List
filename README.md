# Appointment-List

Simple Python CLI for managing appointments in Postgres.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in Postgres connection details
```

## Usage

```bash
python main.py add "Dentist" 2026-05-01T14:30 --notes "bring insurance card"
python main.py list
python main.py remove 1
```

Postgres is provisioned via DevLift (see `.devlift/project.json`). The app
reads discrete `POSTGRES_*` env vars and builds the connection internally.

