# Full Auth Flask Backend - Productivity App

## Project Description
A secure RESTful Flask API backend designed for a productivity application. Features secure JWT user authentication, pagination for resource indices, and route protection ensuring users can only manage their own records.

## Installation Instructions
1. Install dependencies:
   ```bash
   pipenv install
   ```
2. Initialize and run database migrations:
   ```bash
   export FLASK_APP=app.py
   flask db upgrade
   ```
3. Seed the database with fake data:
   ```bash
   python seed.py
   ```

## Running the Application
```bash
pipenv shell
flask run --port=5555
```

## API Endpoint Reference Document

| HTTP Method | Endpoint | Description | Protected |
| :--- | :--- | :--- | :--- |
| **POST** | `/signup` | Register a new account | No |
| **POST** | `/login` | Authenticate user and receive JWT Token | No |
| **GET** | `/resources` | View paginated list of resources owned by user | **Yes** |
| **POST** | `/resources` | Create a new user resource record | **Yes** |
| **GET** | `/resources/<id>` | View details of a specific resource | **Yes** |
| **PATCH** | `/resources/<id>` | Update an existing resource owned by user | **Yes** |
| **DELETE**| `/resources/<id>` | Delete a resource owned by user | **Yes** |