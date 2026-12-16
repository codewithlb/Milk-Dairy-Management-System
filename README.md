# 🥛 Milk Dairy Management System

A backend-based **Milk Dairy Management System** designed to manage farmers, daily milk collections, payments, reports, and receipts efficiently.

The project is built using **Python, FastAPI, PostgreSQL, and SQLAlchemy**, with JWT-based authentication and a RESTful API architecture.

---

## 🚀 Features

### 🔐 Authentication

- Admin login
- JWT authentication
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

## 🛠️ Tech Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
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

### Development Tools

- Git
- GitHub
- VS Code
- Uvicorn
- Docker
- Docker Compose

---

## 🏗️ System Architecture

```text
Flutter Application
        │
        │ REST API
        ▼
   FastAPI Backend
        │
        │ SQLAlchemy ORM
        ▼
   PostgreSQL Database
```

The backend provides REST APIs that can be consumed by the Flutter mobile application or other client applications.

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
└── README.md
```

---

## 🔌 API Modules

The backend is organized into separate API modules:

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

This modular router structure keeps the FastAPI application organized and easier to maintain.

---

## 📚 API Documentation

FastAPI provides interactive API documentation through Swagger UI.

### Swagger UI

https://milk-dairy-backend-vatt.onrender.com/docs

### Live API

https://milk-dairy-backend-vatt.onrender.com

---

## 🗄️ Database

The application uses **PostgreSQL** as the primary database.

Main database tables include:

```text
admins
farmers
milk_collection
payments
```

The milk collection module prevents duplicate entries using:

```text
farmer_id
collection_date
shift
```

This ensures that the same farmer cannot have duplicate morning or evening collection records for the same date.

---

## 🐳 Docker

The backend is containerized using Docker.

Docker Compose can be used to run the backend and PostgreSQL database together.

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

---

## ▶️ Run Locally

### 1. Clone the repository

```bash
git clone <BACKEND_GITHUB_URL>
cd <PROJECT_FOLDER>
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure the database URL and JWT settings.

Example:

```env
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

### 6. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🌐 Deployment

The FastAPI backend is deployed on **Render** using Docker.

### Live Backend

https://milk-dairy-backend-vatt.onrender.com

### Swagger Documentation

https://milk-dairy-backend-vatt.onrender.com/docs

---

## 📱 Flutter Application

A Flutter frontend has been developed separately to consume the backend REST APIs.

**Flutter Repository:**

`<FLUTTER_GITHUB_URL>`

The Flutter application communicates with the deployed FastAPI backend through REST APIs.

---

## 🔮 Future Improvements

- Complete payment module
- Farmer mobile application
- Online payment gateway integration
- Automatic payment processing
- SMS/WhatsApp notifications
- Advanced analytics dashboard
- Production logging and monitoring
- Cloud-based document storage

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building REST APIs with FastAPI
- PostgreSQL database integration
- SQLAlchemy ORM
- JWT authentication
- OAuth2 authentication flow
- API authorization
- Database migrations with Alembic
- Docker and Docker Compose
- PDF generation
- Excel report generation
- Git and GitHub
- Deploying a backend application to Render
- Connecting a Flutter application with a REST API

---

## 👨‍💻 Developer

**Laxman Bansode**

Computer Engineering Student | Python Backend Developer

### Skills

```text
Python
FastAPI
REST APIs
PostgreSQL
SQLAlchemy
JWT Authentication
Docker
Flutter
Git & GitHub
```

---

⭐ **If you find this project useful, consider giving the repository a star.**
