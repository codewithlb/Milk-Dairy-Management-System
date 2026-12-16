# 🥛 Milk Dairy Management System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)

A backend-based **Milk Dairy Management System** designed to manage farmers, daily milk collections, payments, reports, and receipts efficiently.

The project is built using **Python, FastAPI, PostgreSQL, and SQLAlchemy**, with JWT-based authentication and a RESTful API architecture.

---

## 🚀 Features

### 🔐 Authentication

- Admin login
- JWT authentication
- OAuth2 Password Flow
- Protected API endpoints
- Role-based access control

### 👨‍🌾 Farmer Management

- Add farmer
- View all farmers
- View farmer by ID
- Update farmer
- Delete farmer
- Unique mobile number validation

### 🥛 Milk Collection

- Morning and evening milk collection
- Quantity tracking
- FAT and SNF tracking
- Automatic amount calculation
- Farmer-wise collection
- Date-wise collection
- Daily collection summary
- Duplicate collection prevention

### 💰 Payment Management

- Farmer payment management
- Automatic total liters calculation
- Automatic total amount calculation
- Payment approval
- Mark payment as paid
- Payment method tracking
- Farmer payment history
- Duplicate payment prevention

> 🚧 **Payment Module:** Some payment functionality is currently under development.

### 📊 Reports

- Daily milk collection report
- Farmer-wise report
- Date-range reports
- Total liters
- Total amount
- Excel payment report

### 📄 PDF Receipts

- Generate payment receipts
- Farmer details
- Milk collection details
- Payment information
- Downloadable PDF receipts

---

## 🌐 Live Demo

**Live API:**  
https://milk-dairy-backend-vatt.onrender.com

**Swagger API Documentation:**  
https://milk-dairy-backend-vatt.onrender.com/docs

---

## 🏗️ System Architecture

```text
┌──────────────────────┐
│   Flutter App        │
│   Mobile Frontend    │
└──────────┬───────────┘
           │
           │ REST API
           ▼
┌──────────────────────┐
│   FastAPI Backend    │
│   Python             │
└──────────┬───────────┘
           │
           │ SQLAlchemy ORM
           ▼
┌──────────────────────┐
│   PostgreSQL         │
│   Database           │
└──────────────────────┘
```

The Flutter application communicates with the FastAPI backend through REST APIs, while PostgreSQL is used for persistent data storage.

---

## 🛠️ Tech Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Authentication

- JWT
- OAuth2 Password Flow
- Passlib
- bcrypt

### Database

- PostgreSQL
- SQLAlchemy ORM
- Alembic

### Reporting

- ReportLab
- OpenPyXL

### DevOps

- Docker
- Docker Compose

### Development Tools

- Git
- GitHub
- VS Code
- Uvicorn

---

## 📁 Project Structure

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
├── .gitignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 🔌 API Modules

The backend is organized into modular API routers:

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

This modular structure keeps the FastAPI application organized, maintainable, and easier to extend.

---

## 👨‍🌾 Farmer API

Example endpoints:

```http
GET    /farmers/
POST   /farmers/
GET    /farmers/{farmer_id}
PUT    /farmers/{farmer_id}
DELETE /farmers/{farmer_id}
```

---

## 🥛 Milk Collection API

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

The system prevents duplicate entries for the same:

```text
Farmer + Date + Shift
```

---

## 💰 Payment Module

The payment module manages farmer payment records.

It supports:

```text
Total Liters
Total Amount
Payment Status
Payment Method
Payment Date
Farmer Payment History
```

> 🚧 Some payment functionality is currently under development.

---

## 📊 Reports

The system provides reporting functionality for dairy operations.

Supported reports include:

- Daily milk collection
- Farmer-wise collection
- Date-range collection
- Total milk quantity
- Total collection amount
- Excel payment reports

---

## 📄 PDF Receipts

Payment receipts can be generated as PDF documents.

A receipt can contain:

```text
Farmer Details
Milk Collection Details
Total Quantity
Total Amount
Payment Information
```

PDF generation is implemented using **ReportLab**.

---

## 🗄️ Database

The application uses **PostgreSQL** as the primary database.

Main tables include:

```text
admins
farmers
milk_collection
payments
```

### Milk Collection Constraint

Duplicate milk collection is prevented using:

```text
farmer_id
collection_date
shift
```

For example, the same farmer cannot have two morning collection records for the same date.

---

## 🔐 Security

The API uses JWT-based authentication.

Authentication flow:

```text
User Login
    ↓
Validate Credentials
    ↓
Generate JWT Token
    ↓
Client Stores Token
    ↓
Token Sent With API Request
    ↓
Protected Endpoint
```

Passwords are stored using secure password hashing rather than plain text.

---

## 🐳 Docker

The backend is containerized using Docker.

Start the application using Docker Compose:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

Stop containers:

```bash
docker compose down
```

---

## ▶️ Run Locally

### 1. Clone the Repository

```bash
git clone <BACKEND_GITHUB_URL>
cd <PROJECT_FOLDER>
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file.

Example:

```env
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

> Do not commit your `.env` file to GitHub.

### 6. Run the Backend

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

---

## 📚 API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### OpenAPI

```text
http://127.0.0.1:8000/openapi.json
```

### Production Swagger

https://milk-dairy-backend-vatt.onrender.com/docs

---

## 🌐 Deployment

The backend is deployed on **Render** using Docker.

### Production API
