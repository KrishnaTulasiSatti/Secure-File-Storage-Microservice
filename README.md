# Secure File Storage Microservice

A production-ready backend microservice built using **FastAPI** that provides secure user authentication and file management (upload, download, delete) using **JWT**, **PostgreSQL**, and **Docker**.

This project demonstrates real-world backend engineering concepts including authentication, authorization, database integration, secure file handling, and containerization.

---

## Features

- User Registration & Login  
- JWT-based Authentication & Authorization  
- Secure File Upload  
- Secure File Download  
- File Deletion  
- PostgreSQL Database Integration  
- Docker & Docker Compose Setup  
- Environment-based Configuration  

---

## Tech Stack

| Component | Technology |
|---------|-----------|
| Backend Framework | FastAPI (Python) |
| Authentication | JWT (JSON Web Token) |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| File Storage | Local Disk (Docker Volume) |
| Containerization | Docker & Docker Compose |
| API Testing | curl / Thunder Client |

---

## Project Structure

Secure-File-Storage-Microservice/
│
├── app/
│ ├── api/
│ │ └── routes/
│ │ ├── users.py
│ │ └── files.py
│ ├── core/
│ │ ├── config.py
│ │ └── database.py
│ ├── models/
│ │ ├── base.py
│ │ ├── user.py
│ │ └── file.py
│ ├── schemas/
│ │ ├── user.py
│ │ └── file.py
│ ├── services/
│ │ ├── auth.py
│ │ ├── jwt.py
│ │ └── auth_dependency.py
│ └── main.py
│
├── docker/
│ ├── Dockerfile
│ └── docker-compose.yml
│
├── uploads/
├── requirements.txt
├── .env
└── README.md

---

## Environment Variables

Create a `.env` file in the project root:

APP_NAME=File Storage Service
APP_ENV=development

DB_HOST=postgres
DB_PORT=5432
DB_NAME=filestorage
DB_USER=postgres
DB_PASSWORD=postgres

JWT_SECRET_KEY=supersecretkey
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=30

UPLOAD_DIR=uploads


---

## Running the Project Using Docker

### Step 1: Navigate to docker folder
```bash
cd docker
Step 2: Build and start containers
bash
Copy code
docker-compose up --build
Copy code
http://127.0.0.1:8000
```
##  Authentication Flow
Register User

POST /users/register

Login User

POST /users/login

Returns JWT Access Token

Authorize Requests

Add token to request header:

makefile
Copy code
Authorization: Bearer <access_token>
Authenticated endpoints are tested using curl or Thunder Client, which is standard practice in production environments.

## File APIs
Operation	Endpoint	Method
Upload File	/files/upload	POST
Download File	/files/download/{id}	GET
Delete File	/files/delete/{id}	DELETE

All file APIs are JWT-protected.

## Testing Examples (curl)
Upload File

```bash
Copy code
curl -X POST "http://127.0.0.1:8000/files/upload" \
-H "Authorization: Bearer <TOKEN>" \
-F "uploaded_file=@test.txt"
Download File
bash
Copy code
curl -X GET "http://127.0.0.1:8000/files/download/1" \
-H "Authorization: Bearer <TOKEN>" \
--output downloaded.txt
Delete File
bash
Copy code
curl -X DELETE "http://127.0.0.1:8000/files/delete/1" \
-H "Authorization: Bearer <TOKEN>"
```

## Project Status
✔ Secure Authentication Implemented

✔ File Upload / Download / Delete Working

✔ Dockerized Backend

✔ Production-ready Architecture

## Key Learnings
JWT Authentication & Authorization

Secure File Handling

PostgreSQL with SQLAlchemy ORM

Docker-based Microservices

Real-world Backend Debugging

## Author
Satti Krishna Tulasi