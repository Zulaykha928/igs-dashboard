# Inclusive Growth Score Dashboard

## Project Overview
This project is a web application that allows users to
explore census tract data and compare inclusive growth
scores. It uses a FastAPI backend, SQLite database,
and an interactive Streamlit dashboard.

## Features
- Secure user login using JWT authentication
- View all census tract records
- Search for an individual census tract
- Interactive bar charts
- Compare inclusion, growth, economy, and community scores
- Automated API testing

## Technologies Used
- Python 3.12
- FastAPI
- SQLite
- SQLAlchemy
- Streamlit
- Pandas
- Plotly
- Pytest
- JWT Authentication

## Project Files
- main.py: FastAPI backend and authentication
- database.py: Database setup and data loading
- dashboard.py: Interactive user dashboard
- igs_data.csv: Census tract dataset
- requirements.txt: Required Python packages
- tests/test_api.py: Automated API tests
- .env: Local environment variables
- .gitignore: Excludes private and unnecessary files

## Installation

Create a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a local .env file with JWT_SECRET_KEY set to
a newly generated secret and JWT_ALGORITHM set to HS256.
Do not commit the .env file.

Initialize the database:

```bash
python database.py
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload --port 8000
```

Open a second terminal and start Streamlit:

```bash
source .venv/bin/activate
streamlit run dashboard.py
```

API documentation: http://localhost:8000/docs

Dashboard: http://localhost:8501

## API Endpoints
- POST /token: User authentication
- GET /tracts/: Retrieve all census tracts
- GET /tracts/{census_tract}: Retrieve one census tract
- GET /users/me: Retrieve current user information

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

All six automated tests passed successfully.

## Results
The application successfully loads 10 census tract
records, authenticates users, retrieves data, and
displays interactive visualizations.

## Author
Zulaykha Zidor
Clark Atlanta University
December 2026

Set DEMO_PASSWORD in the .env file to a private
password of your choice. Use the username admin
and your configured password to log in.