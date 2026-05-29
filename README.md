# 🚀 FastAPI Authentication Service

This repository implements a secure user authentication and authorization system using **FastAPI**, **PostgreSQL (SQLAlchemy 2.0 ORM)**, and **Docker**. The project showcases clean architectural design, secure data handling, and containerized deployment using modern Python backend development standards.

## 📂 Project Highlights & Features

* **OAuth2 with JWT:** Secure user authentication flow using JSON Web Tokens (JWT) with strict expiration handling (`ExpiredSignatureError`).
* **Credential Security:** Robust password hashing and verification leveraging **Passlib** with the **Bcrypt** backend.
* **Modern SQLAlchemy 2.0:** Utilizing the latest ORM features such as `Mapped`, `mapped_column`, `DeclarativeBase`, and `db.scalars(select(...))` for clean, type-safe database queries.
* **FastAPI Lifespan Management:** Automated database initialization utilizing the modern `asynccontextmanager` lifespan protocol.
* **Strict Configuration:** Centralized environment variable management and validation using **Pydantic Settings (v2)**.
* **Containerization:** Isolated environment management using **Docker** and **Docker Compose** with healthcheck dependencies to synchronize service startup.

---

## 🏗 Repository Structure

The project follows a clean, modular structure where each file has a single responsibility:

* `main.py` - Application entry point, lifespan configuration, and routing definitions.
* `models.py` - SQLAlchemy database schemas using modern 2.0 type mapping.
* `schemas.py` - Pydantic v2 models for data validation, serialization, and type safety.
* `database.py` - Connection engine, Pydantic settings loading, and session management (`get_db`).
* `auth.py` - Core security operations, token generation, and authentication dependencies.

---

## 🛠 Technologies Used

* **Language:** Python 3.12+
* **Framework:** FastAPI
* **ORM:** SQLAlchemy 2.0
* **Database:** PostgreSQL
* **Security:** PyJWT, Passlib (Bcrypt)
* **Settings:** Pydantic Settings v2
* **DevOps:** Docker, Docker Compose

---

## 🚀 How to Run the Project Locally

### 📋 Prerequisites

* **Docker** and **Docker Compose**
* **Git**

### 💻 Step-by-Step Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/DiegoJDArias/fastapi-authentication.git
   cd fastapi-authentication
   ```

2. **Configure Environment Variables:**
   Create a `.env` file in the root directory. You can copy the template from `.env.example`:
   ```bash
   cp .env.example .env
   ```

3. **Open the .env file and fill in the required values, then start the application with Docker Compose:**
   ```bash
   docker-compose up --build
   ```
💡 *Note: The API container (`web`) will automatically wait for the PostgreSQL container (`db`) to pass its healthcheck (`pg_isready`) before starting up.*

---

## 🗺 API Endpoints & Documentation

Once the containers are active, you can interact with the API by visiting **`http://localhost:8000/docs`**.

### 🔐 Authentication Flow
1. **`POST /register`**: Registers a new user. Validates that the email is unique and hashes the password before storing it.
2. **`POST /login`**: Authenticates credentials via OAuth2 form data. Returns a Bearer Access Token.
3. **`GET /users/me`**: A **protected route** that requires the Bearer Token in the authorization header. Decodes the JWT, validates user existence, and verifies expiration.

