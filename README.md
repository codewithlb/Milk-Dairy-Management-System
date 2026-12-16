# 🥛 Milk Dairy Management System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Alembic](https://img.shields.io/badge/Alembic-Migrations-orange)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Flutter](https://img.shields.io/badge/Flutter-Mobile%20App-blue)

A full-stack **Milk Dairy Management System** designed to manage farmers, daily milk collections, payments, reports, and receipts through a modern REST API and Flutter application.

The backend is built with **Python, FastAPI, PostgreSQL, SQLAlchemy, and Alembic**, containerized using **Docker**, and deployed on **Render**.

The project demonstrates practical backend development concepts including REST API design, authentication, database management, validation, migrations, reporting, PDF generation, Docker deployment, and Flutter API integration.

---

## 🚀 Live Demo

### 🌐 Live Backend API

**Production API:**

https://milk-dairy-backend-vatt.onrender.com

### 📚 Swagger API Documentation

**Interactive Swagger UI:**

https://milk-dairy-backend-vatt.onrender.com/docs

FastAPI automatically provides interactive API documentation through Swagger UI and an OpenAPI schema.

---

# ✨ Features

## 🔐 Authentication

- Admin login
- JWT-based authentication
- OAuth2 Password Flow
- Protected API endpoints
- Secure password hashing
- Authentication dependencies for protected routes

---

## 👨‍🌾 Farmer Management

- Add farmer
- View all farmers
- View farmer by ID
- Update farmer
- Delete farmer
- Farmer information management
- Unique mobile number validation
- Farmer-wise milk collection history

---

## 🥛 Milk Collection

The system supports daily milk collection management.

### Collection Information

- Farmer
- Collection date
- Morning / Evening shift
- Milk quantity
- FAT
- SNF
- Rate
- Total amount

### Collection Features

- Morning milk collection
- Evening milk collection
- Automatic amount calculation
- Farmer-wise collection
- Date-wise collection
- Daily collection summary
- Duplicate collection prevention

A farmer cannot have multiple collection records for the same:

```text
Farmer + Date + Shift
```

---

## 💰 Payment Management

The payment module is designed to manage farmer payments.

### Supported functionality

- Farmer payment records
- Total milk quantity calculation
- Total amount calculation
- Payment status
- Payment method
- Payment date
- Farmer payment history
- Duplicate payment prevention

> 🚧 **Note:** Some advanced payment functionality is still under development.

---

## 📊 Reports

The system provides reporting functionality for dairy operations.

### Reports include

- Daily milk collection report
- Farmer-wise collection report
- Date-range report
- Total milk quantity
- Total collection amount
- Payment reports
- Excel report generation

---

## 📄 PDF Receipts

Payment receipts can be generated as PDF documents.

Receipt information can include:

```text
Farmer Details
Milk Collection Details
Total Quantity
Total Amount
Payment Information
```

PDF generation is implemented using **ReportLab**.

---

# 🏗️ System Architecture

```text
                    ┌───────────────────────┐
                    │      Flutter App      │
                    │    Mobile Frontend    │
                    └───────────┬───────────┘
                                │
                                │ HTTP / REST API
                                ▼
                    ┌───────────────────────┐
                    │    FastAPI Backend    │
                    │        Python         │
                    └───────────┬───────────┘
                                │
                                │ SQLAlchemy ORM
                                ▼
                    ┌───────────────────────┐
                    │      PostgreSQL       │
                    │       Database        │
                    └───────────────────────┘
```

### Architecture Flow

```text
Flutter
   ↓
REST API
   ↓
FastAPI
   ↓
Authentication / Validation
   ↓
SQLAlchemy
   ↓
PostgreSQL
```

The Flutter application communicates with the FastAPI backend through REST APIs, while PostgreSQL provides persistent data storage.

---

# 🛠️ Tech Stack

## Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn

## Authentication

- JWT
- OAuth2 Password Flow
- Passlib
- bcrypt

## Database

- PostgreSQL
- SQLAlchemy ORM
- Alembic

## Reporting

- ReportLab
- OpenPyXL

## Frontend

- Flutter
- Dart
- REST API integration

## DevOps

- Docker
- Docker Compose
- Render

## Development Tools

- Git
- GitHub
- VS Code

---

# 📁 Backend Project Structure

```text
backend/
│
├── app/
│   ├── database/
│   ├── dependencies/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── alembic/
│
├── .gitignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# 🔌 API Modules

The backend is organized using modular FastAPI routers.

```text
Authentication
Farmers
Milk Collection
Payments
Dashboard
Reports
Ledger
Receipts
```

This structure keeps the application modular, maintainable, and easier to extend.

---

# 👨‍🌾 Farmer API

Example endpoints:

```http
GET    /farmers/
POST   /farmers/
GET    /farmers/{farmer_id}
PUT    /farmers/{farmer_id}
DELETE /farmers/{farmer_id}
```

These endpoints provide CRUD operations for farmer management.

---

# 🥛 Milk Collection API

Example endpoints:

```http
GET    /milk-collections/
POST   /milk-collections/
```

The collection system records:

```text
Farmer
Date
Shift
Quantity
FAT
SNF
Rate
Amount
```

### Duplicate Prevention

The application prevents duplicate collection records for the same:

```text
Farmer + Collection Date + Shift
```

For example:

```text
Farmer: 101
Date: 2026-12-16
Shift: Morning
```

cannot be inserted twice.

---

# 💰 Payment Module

The payment module manages farmer payment records.

Example information:

```text
Farmer
Total Liters
Total Amount
Payment Status
Payment Method
Payment Date
```

> 🚧 Advanced payment functionality and online payment integration are planned improvements.

---

# 📊 Reports

The reporting system helps analyze dairy collection and payment information.

Available report types include:

```text
Daily Collection
Farmer-wise Collection
Date-range Collection
Total Liters
Total Amount
Payment Report
```

Excel reports are generated using **OpenPyXL**.

---

# 📄 PDF Receipts

The application supports PDF receipt generation using **ReportLab**.

Example receipt information:

```text
--------------------------------
       MILK DAIRY RECEIPT
--------------------------------

Farmer Name
Farmer Mobile
Collection Period

Total Quantity
Total Amount

Payment Method
Payment Date

--------------------------------
```

---

# 🗄️ Database Design

The application uses **PostgreSQL** as the primary relational database.

Main tables include:

```text
admins
farmers
milk_collection
payments
```

### Milk Collection Constraint

The milk collection table prevents duplicate records using:

```text
farmer_id
collection_date
shift
```

This ensures that one farmer cannot have multiple morning or evening collection entries for the same date.

---

# 🔐 Security

The backend uses JWT-based authentication for protected API endpoints.

### Authentication Flow

```text
User Login
     ↓
Validate Credentials
     ↓
Verify Password
     ↓
Generate JWT Token
     ↓
Client Sends Token
     ↓
Protected API Endpoint
     ↓
Validate Token
     ↓
Return Response
```

Passwords are stored using password hashing instead of plain-text storage.

---

# 🔄 Database Migrations

Database schema changes are managed using **Alembic**.

Example:

```bash
alembic upgrade head
```

Alembic allows database schema changes to be version-controlled and applied consistently across environments.

---

# 🐳 Docker

The backend application is containerized using Docker.

### Start the application

```bash
docker compose up -d
```

### Check containers

```bash
docker compose ps
```

### Stop containers

```bash
docker compose down
```

Docker Compose is also used to run the backend and PostgreSQL database together in the local development environment.

---

# ▶️ Run Locally

## 1. Clone the Repository

```bash
git clone <BACKEND_GITHUB_URL>
cd <PROJECT_FOLDER>
```

Replace `<BACKEND_GITHUB_URL>` with the actual GitHub repository URL.

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

> ⚠️ Never commit `.env` or production secrets to GitHub.

---

## 6. Run Database Migrations

```bash
alembic upgrade head
```

---

## 7. Start FastAPI

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI provides automatic interactive API documentation through Swagger UI and ReDoc.

## Local Swagger

```text
http://127.0.0.1:8000/docs
```

## Local ReDoc

```text
http://127.0.0.1:8000/redoc
```

## Local OpenAPI Schema

```text
http://127.0.0.1:8000/openapi.json
```

## Production Swagger

```text
https://milk-dairy-backend-vatt.onrender.com/docs
```

---

# 🌐 Deployment

The backend is deployed on **Render** using Docker.

### Production Architecture

```text
                    Internet
                       │
                       ▼
              ┌─────────────────┐
              │     Render      │
              │ Docker Backend  │
              └────────┬────────┘
                       │
                       ▼
                FastAPI API
                       │
                       ▼
                 PostgreSQL
```

The production backend is accessible through:

```text
https://milk-dairy-backend-vatt.onrender.com
```

---

# 📱 Flutter Frontend

The project also includes a Flutter frontend application that communicates with the FastAPI backend.

### Frontend responsibilities

- Authentication UI
- Farmer management
- Milk collection management
- Dashboard
- API integration
- Payment-related screens
- Backend communication
- Mobile application interface

### Backend Connection

```text
Flutter App
     ↓
HTTP Request
     ↓
FastAPI REST API
     ↓
PostgreSQL
```

> 📸 Flutter UI screenshots will be added to this README.

---

# 🧪 API Testing

The API can be tested directly through the production Swagger interface.

### Production Swagger

https://milk-dairy-backend-vatt.onrender.com/docs

Swagger provides an interactive interface for:

- Authentication
- Sending API requests
- Testing CRUD operations
- Inspecting request schemas
- Inspecting response schemas
- Testing protected endpoints

---

# 📌 Project Highlights

This project demonstrates practical experience with:

- REST API development
- FastAPI
- Python backend development
- PostgreSQL
- SQLAlchemy ORM
- Alembic migrations
- JWT authentication
- OAuth2 Password Flow
- CRUD operations
- Pydantic validation
- Database constraints
- PDF generation
- Excel report generation
- Docker
- Docker Compose
- Render deployment
- Flutter API integration
- Git and GitHub

---

# 💡 What I Learned

While building this project, I worked with:

```text
REST API Design
Database Relationships
Authentication
JWT Tokens
ORM
Database Migrations
Validation
Error Handling
Docker
Docker Compose
Cloud Deployment
Flutter API Integration
```

The project helped me understand how a backend application moves from local development to a deployed production environment.

---

# 🚧 Future Improvements

Planned improvements include:

- Complete payment workflow
- Online payment gateway integration
- Automated payment processing
- Farmer mobile application improvements
- Advanced dashboard analytics
- Role-based permissions
- Notifications
- Automated testing using Py
