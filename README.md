# Student Management API

A RESTful Student Management API built using **FastAPI, Python, and MySQL**. The project demonstrates backend development concepts including layered architecture, authentication, authorization, database migrations, API testing, and production-oriented configuration.

## Features

### Student Management
- Create, retrieve, update, and delete students.
- Pagination with `skip` and `limit`.
- Filter students by department and minimum age.
- Search students by name and email.
- Sort results by supported fields.

### Authentication and Authorization
- User registration and login.
- Password hashing using `pwdlib`.
- JWT-based authentication.
- Access tokens and refresh tokens.
- Refresh token rotation and revocation.
- Role-based access control (`admin` and `student`).
- Protected API endpoints.

### Database
- MySQL database integration.
- SQLAlchemy ORM.
- Alembic database migrations.
- Relationships, foreign keys, and database constraints.
- Separate test database.

### Code Quality and Reliability
- Layered architecture (Router, Service, Repository).
- Pytest-based testing.
- Request and response logging.
- Environment variable configuration.
- CORS middleware.
- Input validation using Pydantic.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| MySQL | Relational database |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| PyJWT | JWT authentication |
| pwdlib | Password hashing |
| Pydantic | Data validation |
| Pytest | Testing |
| Git & GitHub | Version control |

## Project Structure

```text
student-management-api/
│
├── dependencies/
│   └── auth.py
│
├── migrations/
│   └── ...
│
├── repositories/
│   ├── student_repository.py
│   └── auth_repository.py
│
├── routers/
│   ├── students.py
│   └── auth.py
│
├── services/
│   ├── student_service.py
│   └── auth_service.py
│
├── tests/
│   └── ...
│
├── conftest.py
├── database.py
├── jwt_handler.py
├── logging_config.py
├── main.py
├── schemas.py
├── security.py
├── sql_models.py
├── requirements.txt
├── alembic.ini
└── .gitignore
```

## Architecture

The application follows a layered architecture:

- **Routers:** Handle HTTP requests, responses, and status codes.
- **Services:** Contain business logic and application rules.
- **Repositories:** Handle database queries and persistence.
- **Dependencies:** Provide reusable authentication and authorization logic.
- **Models and Schemas:** Define database structures and request/response validation.

This separation improves maintainability, readability, and testability.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sasiakula006-prog/student-management-api.git
cd student-management-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `sms.env` file in the project root:

```env
SECRET_KEY=your_secure_secret_key

DB_USERNAME=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=student_management
```

Do not commit `sms.env` or expose your credentials publicly.

### 5. Run database migrations

```bash
alembic upgrade head
```

### 6. Start the application

```bash
fastapi dev main.py
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## Running Tests

The project uses Pytest and a separate test database.

Run:

```bash
pytest
```

Ensure your test database is configured before running the tests.

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `/docs`
- ReDoc: `/redoc`

## Future Improvements

- Docker-based deployment.
- CI/CD integration.
- Cloud deployment.
- Additional monitoring and observability.

## Author

**Sasi Vardhan**

GitHub: [sasiakula006-prog](https://github.com/sasiakula006-prog)

---

*This project is developed as a practical backend engineering project to demonstrate Python API development, database management, authentication, and software architecture.*

## 🐳 Running with Docker

### Prerequisites
- Docker Desktop
- Docker Engine running

### Build Docker Image

```bash
docker build -t student-api .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name student-container --env-file sms.env -e DB_HOST=host.docker.internal student-api
```

### Access API Documentation

Open:

http://localhost:8000/docs

### Useful Docker Commands

```bash
# View running containers
docker ps

# View container logs
docker logs student-container

# Stop container
docker stop student-container

# Remove container
docker rm student-container
```

**Note:** Create your own `sms.env` file with the required database credentials and SECRET_KEY. Never commit environment files or secrets to GitHub.