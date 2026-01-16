# Patient Management API

A **Flask + Flask-RESTX** RESTful API for managing patient check-ups, including batch updates, with Swagger documentation.

---

## Features

- List all patients  
- Retrieve a single patient  
- Create a new patient  
- Update a patient  
- Delete a patient  
- **Batch update multiple patients at once**  
- Swagger documentation at `/api/docs`

---

## Technologies Used

- Python 3.10+  
- Flask  
- Flask-RESTX (for API + Swagger docs)  
- SQLAlchemy (ORM)  
- SQLite (default database, can be replaced with PostgreSQL/MySQL)  

---

## Installation
1. Clone the repository

## Run Project
-  poetry run flask run

## ENDPOINTS
- For Swagger docs  http://127.0.0.1:5000/api/docs 
- You will find the endpoints and parameters for crud operations and batch update operation
Request Urls
http://127.0.0.1:5000/api/patients  POST
http://127.0.0.1:5000/api/patients GET
GET BY ID http://127.0.0.1:5000/api/patients/1
PUT /api/patients/batch_update
