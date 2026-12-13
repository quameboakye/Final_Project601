# Final_Project601: FastAPI Application

## Project Overview

This project implements a FastAPI web application for managing calculations using the BREAD operations:

- **Browse** – View available calculations.
- **Read** – Retrieve an individual calculation.
- **Edit** – Update an existing calculation.
- **Add** – Create a new calculation.
- **Delete** – Remove a calculation.

The application includes user authentication, database integration, automated testing, Docker containerization, security scanning, and continuous integration and deployment (CI/CD).

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.10 |
| Web Framework | FastAPI |
| Database | PostgreSQL 17 |
| ORM | SQLAlchemy 2 |
| Data Validation | Pydantic |
| Authentication | JWT |
| Password Security | Passlib / bcrypt |
| API Documentation | Swagger UI / OpenAPI |
| Frontend | HTML, Jinja2, CSS |
| Testing | Pytest |
| End-to-End Testing | Playwright |
| Containerization | Docker / Docker Compose |
| Vulnerability Scanning | Trivy |
| Security Exceptions | OpenVEX |
| CI/CD | GitHub Actions |
| Container Registry | Docker Hub |

---

## 1. Project Repository

**GitHub Repository:**

https://github.com/quameboakye/Final_Project601

**Docker Hub Repository:**

https://hub.docker.com/r/slasha1982/final_project601

The project uses the `main` branch for development and deployment.

Clone the repository:

```bash
git clone git@github.com:quameboakye/Final_Project601.git
cd Final_Project601
```

---

## 2. Prerequisites

Install the following software before setting up the project:

- Git
- Python 3.10
- Docker Desktop
- Docker Compose

### Install Git

Verify Git:

```bash
git --version
```

Git downloads:

https://git-scm.com/downloads

### Install Python 3.10

Verify Python:

```bash
python3 --version
```

Python downloads:

https://www.python.org/downloads/

### Install Docker Desktop

Download Docker Desktop:

https://www.docker.com/products/docker-desktop/

Verify Docker:

```bash
docker --version
docker compose version
```

Make sure Docker Desktop is running before executing Docker commands.

---

## 3. Python Environment Setup

Python 3.10 is used for this project to maintain compatibility with the application's pinned dependencies.

Create a virtual environment:

```bash
python3.10 -m venv venv310
```

Activate it on Linux / macOS:

```bash
source venv310/bin/activate
```

Install the required dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The `requirements.txt` file contains the project's pinned Python package versions.

To deactivate the environment:

```bash
deactivate
```

---

## 4. Environment Configuration

The application uses environment variables for database connectivity and authentication configuration.

The Docker Compose configuration provides development defaults for:

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL application database connection |
| `TEST_DATABASE_URL` | Test database connection |
| `JWT_SECRET_KEY` | JWT access-token signing secret |
| `JWT_REFRESH_SECRET_KEY` | JWT refresh-token signing secret |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access-token expiration |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Refresh-token expiration |
| `BCRYPT_ROUNDS` | Password hashing work factor |

The values in the Docker Compose file are development defaults. Replace default secrets with secure values for production deployments. Never commit production credentials or access tokens to GitHub.

---

## 5. Running the Application with Docker Compose

Docker Compose starts the application and its supporting services.

The project includes three services:

| Service | Container | Port |
|---|---|---|
| FastAPI Application | `Final_Project601` | 8000 |
| PostgreSQL | PostgreSQL 17 | 5432 |
| pgAdmin | pgAdmin | 5050 |

### Build and start the services

From the project root:

```bash
docker compose up --build -d
```

### Check running containers

```bash
docker compose ps
```

### View application logs

```bash
docker compose logs -f web
```

### Stop the services

```bash
docker compose down
```

To remove the containers and database volumes:

```bash
docker compose down -v
```

**Warning:** Removing volumes deletes the persisted PostgreSQL data.

---

## 6. Accessing the Application

After starting Docker Compose, access the following services.

| Service | URL |
|---|---|
| FastAPI Application | http://localhost:8000 |
| Swagger API Documentation | http://localhost:8000/docs |
| ReDoc API Documentation | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |
| pgAdmin | http://localhost:5050 |

### Health Check

The application provides a health endpoint:

```bash
curl -i http://localhost:8000/health
```

A successful response returns HTTP 200 with a healthy application status.

### API Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://localhost:8000/docs

Swagger UI can be used to explore the API endpoints and submit requests.

---

## 7. Application Functionality

### Authentication

The application includes user authentication using JSON Web Tokens (JWT).

Authentication functionality includes:

- User registration.
- User login.
- Password hashing.
- JWT-based authentication.
- Protected application operations.

### BREAD Calculations

The application supports the five BREAD operations:

| Operation | Description |
|---|---|
| Browse | Retrieve a collection of calculations |
| Read | Retrieve an individual calculation |
| Edit | Update a calculation |
| Add | Create a calculation |
| Delete | Delete a calculation |

Supported calculation types:

| Calculation Type | Example Inputs | Result |
|---|---|---|
| Addition | `[10, 20, 30]` | `60` |
| Subtraction | `[20, 5]` | `15` |
| Multiplication | `[7, 8]` | `56` |
| Division | `[20, 4]` | `5` |
| Exponentiation | `[2, 3]` | `8` |

#### Exponentiation Feature

Exponentiation is the additional calculation type implemented for the final project. It accepts exactly two numeric inputs: a base and an exponent.

For example:

- `[2, 3]` produces `8`.
- `[5, 0]` produces `1`.
- `[2, -2]` produces `0.25`.

The application validates the number of inputs and rejects invalid or non-finite results. Invalid exponentiation updates return an HTTP 400 response without replacing the original calculation.

The feature is integrated into the calculation model, Pydantic schemas, API, dashboard, edit preview, and calculation details page.

The application uses PostgreSQL for persistent data storage and SQLAlchemy for database operations.

---

## 8. Running Tests

The project uses Pytest for automated testing.

### Activate the virtual environment

```bash
source venv310/bin/activate
```

### Run all tests

```bash
pytest
```

### Run unit tests

```bash
pytest tests/unit/
```

### Run integration tests

```bash
pytest tests/integration/
```

### Run end-to-end tests

```bash
pytest tests/e2e/
```

### Generate a coverage report

```bash
pytest --cov=app --cov-report=term-missing --cov-report=html
```

Open the HTML coverage report:

```text
htmlcov/index.html
```

The project also includes dedicated dnspython security regression tests, described in the Security section.

---

## 9. Security and Vulnerability Scanning

Security is incorporated into the Docker build and CI/CD workflow.

### Trivy Vulnerability Scanner

Trivy scans the application Docker image for vulnerabilities.

The CI/CD security stage uses:

- HIGH and CRITICAL vulnerability severity levels.
- `--ignore-unfixed` to exclude vulnerabilities without available fixes.
- Exit code 1 when applicable vulnerabilities are detected.
- OpenVEX to document the reviewed dnspython mitigations.

### dnspython Security Backports

The project retains its Python 3.10 environment and pinned dnspython 2.8.0 dependency.

Two upstream security fixes have been backported and included in the Docker image:

1. DNS compression pointer-chain length protection.
2. WKS bitmap and service-number validation.

The backported source files are located in:

```text
security/
├── dnspython/
│   ├── name.py
│   └── WKS.py
└── tests/
    └── test_dnspython_backports.py
```

### Run Security Regression Tests

The following command runs the security regression tests inside the built Docker image:

```bash
docker run --rm \
  --entrypoint python \
  -v "$PWD/security:/security:ro" \
  final_project601-web:latest \
  -m unittest discover -s /security/tests -v
```

The regression tests verify:

- Acceptance of a compression pointer chain within the permitted limit.
- Rejection of an excessive compression pointer chain.
- Rejection of oversized WKS bitmaps.
- Rejection of invalid WKS service numbers.

### OpenVEX

The project includes:

```text
dnspython-backport.openvex.json
```

This file documents the reviewed dnspython vulnerabilities and the corresponding inline mitigations.

The VEX information is supplied to Trivy during the security scan. The vulnerability threshold is not disabled or lowered.

---

## 10. Continuous Integration and Continuous Deployment

GitHub Actions automates testing, security verification, and Docker Hub deployment.

**Workflow file:**

```text
.github/workflows/test.yml
```

The workflow runs on pushes and pull requests targeting `main`.

### CI/CD Pipeline

The workflow contains three jobs.

#### Job 1: Test

- Runs on Ubuntu 24.04.
- Sets up Python 3.10.
- Installs project dependencies.
- Installs Playwright.
- Runs unit tests.
- Runs integration tests.
- Runs end-to-end tests.

#### Job 2: Security

- Runs after the Test job succeeds.
- Builds the Docker image.
- Executes dnspython security regression tests.
- Runs Trivy vulnerability scanning.
- Applies the project's OpenVEX document.

#### Job 3: Deploy

- Runs after the Security job succeeds.
- Deploys from the `main` branch.
- Authenticates with Docker Hub.
- Builds and publishes a multi-platform Docker image.

### Docker Hub Deployment

The workflow publishes:

```text
slasha1982/final_project601:latest
slasha1982/final_project601:<commit-sha>
```

The workflow uses GitHub repository secrets:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

Configure these under:

GitHub Repository → Settings → Secrets and variables → Actions.

### View CI/CD Results

GitHub Actions:

https://github.com/quameboakye/Final_Project601/actions

Docker Hub:

https://hub.docker.com/r/slasha1982/final_project601

A successful pipeline requires all three jobs—Test, Security, and Deploy—to pass.

---

## 11. Project Structure

The main project structure is:

```text
Final_Project601/
│
├── .github/
│   └── workflows/
│       └── test.yml
│
├── app/
│   ├── auth/
│   ├── models/
│   ├── schemas/
│   ├── config.py
│   ├── database.py
│   ├── database_init.py
│   └── main.py
│
├── docs/
│
├── security/
│   ├── dnspython/
│   │   ├── name.py
│   │   └── WKS.py
│   └── tests/
│       └── test_dnspython_backports.py
│
├── templates/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── Dockerfile
├── docker-compose.yml
├── dnspython-backport.openvex.json
├── init-db.sh
├── main.py
├── pytest.ini
├── requirements.txt
├── README.md
└── REFLECTION.md
```

---

## 12. Git Workflow and Submission

Check the current Git status:

```bash
git status
```

Stage project changes:

```bash
git add README.md
```

Commit the README update:

```bash
git commit -m "Update Final_Project601 project README"
```

Push to GitHub:

```bash
git push origin main
```

Verify the latest workflow:

```bash
gh run list --limit 5
```

GitHub repository:

https://github.com/quameboakye/Final_Project601

---

## 13. Useful Commands Cheat Sheet

| Action | Command |
|---|---|
| Activate virtual environment | `source venv310/bin/activate` |
| Install dependencies | `pip install -r requirements.txt` |
| Run all tests | `pytest` |
| Run unit tests | `pytest tests/unit/` |
| Run integration tests | `pytest tests/integration/` |
| Run E2E tests | `pytest tests/e2e/` |
| Generate coverage | `pytest --cov=app --cov-report=html` |
| Build Docker image | `docker build -t final_project601-web:latest .` |
| Start Docker Compose | `docker compose up --build -d` |
| Check containers | `docker compose ps` |
| View application logs | `docker compose logs -f web` |
| Stop containers | `docker compose down` |
| Check application health | `curl -i http://localhost:8000/health` |
| View Git status | `git status` |
| Push to GitHub | `git push origin main` |
| View GitHub Actions | `gh run list --limit 5` |

---

## 14. Important Notes

- Python 3.10 is the project's target Python version.
- Install dependencies using the pinned `requirements.txt`.
- Docker Desktop must be running before using Docker Compose.
- PostgreSQL is started through Docker Compose.
- Do not commit production secrets, passwords, or Docker Hub access tokens.
- The security backports and OpenVEX document are part of the project's security implementation.
- The GitHub Actions workflow must pass Test, Security, and Deploy before deployment is considered successful.

---

## 15. Quick Links

- [GitHub Repository](https://github.com/quameboakye/Final_Project601)
- [GitHub Actions](https://github.com/quameboakye/Final_Project601/actions)
- [Docker Hub Repository](https://hub.docker.com/r/slasha1982/final_project601)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Python Downloads](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Git Downloads](https://git-scm.com/downloads)
- [Trivy Documentation](https://trivy.dev/)
- [OpenVEX](https://openvex.dev/)

---

## 16. Development History and Final Verification

### Development milestones

The project was developed incrementally in a separate GitHub repository, using the Module 14 application as its starting foundation.

The Git history records these major milestones:

1. Initialized the independent Final_Project601 repository.
2. Updated project references and deployment configuration.
3. Implemented exponentiation in the calculation model.
4. Added exponentiation schema validation.
5. Handled invalid exponentiation updates and added model tests.
6. Integrated exponentiation into the API and browser interface.
7. Expanded calculation model and schema tests.
8. Expanded authentication dependency and user authentication tests.
9. Added JWT, application route, Redis, and user schema tests.
10. Added dnspython security backports and regression tests.
11. Configured Docker image security scanning and OpenVEX.
12. Automated testing, security verification, and Docker Hub deployment through GitHub Actions.

### Final automated verification

The latest recorded local test run produced these results:

| Check | Result |
|---|---|
| Automated tests | 192 passed, 1 skipped |
| Application test coverage | 97% |
| Dependency consistency | No broken requirements |
| GitHub Actions | Test, Security, and Deploy passed |
| Docker image | Published to Docker Hub |

The local test run reported one non-blocking Starlette deprecation warning concerning the use of httpx with starlette.testclient.

The successful GitHub Actions run recorded during project verification was run 48654450830.

### Docker deployment and browser verification

The published image was pulled from Docker Hub and run separately from the Module 14 application.

The isolated deployment used:

- Application: `http://localhost:8001`
- Health endpoint: `http://localhost:8001/health`
- A separate PostgreSQL container and host port.
- A dedicated Docker network and persistent database volume.

The following application behavior was checked in the browser:

- User login and dashboard access.
- Addition, subtraction, multiplication, and division.
- Exponentiation, including a calculation producing 8 from inputs 2 and 3.
- Individual calculation detail pages.
- Editing an existing exponentiation calculation.
- Deleting a calculation.
- Rejection of invalid exponentiation input.
- Application health endpoint.
- Swagger API documentation.

A division-by-zero attempt was rejected and did not create a history record. The browser displayed an unformatted `[object Object]` error message for this case. This remains a known frontend error-display limitation.

### Source control and deployment

Development was recorded through incremental commits on the main branch and pushed to:

https://github.com/quameboakye/Final_Project601

The deployment workflow publishes the image to:

https://hub.docker.com/r/slasha1982/final_project601

The GitHub Actions pipeline is configured so deployment follows successful testing and security verification.
