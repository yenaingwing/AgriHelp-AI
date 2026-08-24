AgriHelp AI 🌱

AgriHelp AI is a full-stack agricultural assistance web application designed to help users identify common crop problems and receive AI-powered agricultural advice.

Tech Stack

HTML, CSS, JavaScript

Python

Flask

Flask-SQLAlchemy

SQLite

Gemini API

Current Status

Completed

Flask application foundation

Environment-based configuration

SQLAlchemy database integration

SQLite database

User model

Crop model

Crop problem model

Diagnosis/history model

Basic project structure

Planned

User signup/login/logout

Password hashing

Session authentication

Dashboard

Crop/problem management

AI agricultural diagnosis

Diagnosis history

Basic admin functions where necessary

Security hardening

Testing

Deployment

Project Structure

AgriHelp-AI/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── crop.py
│   │   └── diagnosis.py
│   ├── routes/
│   ├── services/
│   ├── templates/
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
├── instance/
│   └── agrihelp.db
├── tests/
├── .env
├── .env.example
├── .gitignore
├── config.py
├── requirements.txt
├── run.py
└── README.md

Requirements

Python 3.10+ recommended

pip

Modern web browser

Gemini API key when AI integration is enabled

Installation

1. Create and activate a virtual environment

Windows:

python -m venv .venv
.venv\Scripts\activate

2. Install dependencies

python -m pip install -r requirements.txt

3. Configure environment variables

Create .env in the project root:

SECRET_KEY=change-this-to-a-random-secret
DATABASE_URL=sqlite:///agrihelp.db
GEMINI_API_KEY=your-gemini-api-key

Never commit .env or a real API key to GitHub.

4. Run the application

python run.py

Open:

http://127.0.0.1:5000

Database

SQLite is used for development because it is simple and requires no separate database server.

SQLAlchemy manages the database.

Main tables:

users — users and roles

crops — available crops

crop_problems — problems associated with crops

diagnoses — user-specific AI diagnosis history

The local database should normally not be committed to GitHub.

Architecture

Browser
   │
   ▼
Flask
   ├── Routes
   ├── Authentication
   ├── Validation
   ├── Business Logic
   │
   ├── SQLAlchemy ───► SQLite
   │
   └── AI Service ───► Gemini API

The Gemini API key stays on the backend and is loaded from environment variables.

Security

The application is designed to use:

Password hashing

Backend authentication

Authorization

SQLAlchemy database access

Environment variables for secrets

.gitignore for sensitive/local files

User-specific diagnosis records

Input validation

Never place the Gemini API key in frontend JavaScript.

If a real API key has already been exposed or committed to Git, revoke/rotate it.

Testing

Tests will be added under tests/.

Planned coverage:

Signup

Login

Logout

Password hashing

Invalid input

Protected routes

Database operations

AI requests

AI failures

User-specific history

Authorization

Admin functionality

Git Workflow

For a feature:

git switch -c feature-authentication

Then:

git add .
git commit -m "Implement user authentication"
git push -u origin feature-authentication

Review and merge the feature into the appropriate main/development branch.

Roadmap

Foundation

Authentication

Dashboard

Crop/problem data

AI integration

Diagnosis history

Admin functionality

Security hardening

Testing

Deployment

