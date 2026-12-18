# Patient & Invoice Management System

A Django-based web application designed to streamline patient management, admission records, medical services, invoice generation, medicine management, and payment tracking.

The application provides a centralized platform to manage patient information, maintain financial records, calculate outstanding dues, and generate patient-wise financial ledgers.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation and Setup](#installation-and-setup)
- [Environment Configuration](#environment-configuration)
- [Database Configuration](#database-configuration)
- [Running the Application](#running-the-application)
- [Docker Deployment](#docker-deployment)
- [Application URLs](#application-urls)
- [Invoice Calculation Workflow](#invoice-calculation-workflow)
- [PDF Generation](#pdf-generation)
- [Security Considerations](#security-considerations)
- [Future Enhancements](#future-enhancements)

---

## Overview

The Patient & Invoice Management System is developed using Django and PostgreSQL.

It is intended to simplify administrative and financial operations in healthcare and rehabilitation facilities.

The application brings together patient admission management, medical records, service management, medicine records, billing, and payment tracking.

Its modular Django architecture separates different business functionalities into individual applications, making the system easier to maintain and extend.

## Key Features

### 1. Patient Management

- Register and maintain patient information.
- Generate unique patient identification numbers automatically.
- Maintain patient admission and discharge details.
- Record personal and guardian information.
- Maintain medical and psychological history.
- Store patient-related documents.
- Track patient admission types and rehabilitation programs.
- Manage patient status (Active/Discharge).

### 2. Account Management

- User registration.
- User login and logout.
- Django authentication integration.
- Login-protected application views.

### 3. Dashboard

- Centralized application dashboard.
- Access to different application modules.
- Overview of application operations.

### 4. Medicine Management

- Maintain medicine records.
- Store medicine pricing information.
- Associate medicines with invoice particulars.

### 5. Service Management

- Maintain service-related records.
- Include service charges in patient invoices.
- Support different billing particulars, including consultation, accommodation, and other rehabilitation-related charges.

### 6. Invoice Management

- Generate unique invoice numbers automatically.
- Associate invoices with individual patients.
- Maintain invoice periods and invoice dates.
- Add multiple billing particulars.
- Include medicine charges.
- Calculate quantities, rates, and discounts.
- Calculate invoice totals automatically.
- Carry forward outstanding balances from previous invoices.
- Track received amounts and pending dues.

### 7. Payment and Patient Ledger

- Maintain patient-wise financial records.
- Track previous outstanding balances.
- Generate patient ledger reports.
- Export ledger information as PDF documents.

### 8. Document Management

The application supports uploading and maintaining patient-related documents, including:

- Admission forms.
- Patient identification documents.
- Guardian identification documents.
- Medical history documents.
- Prescriptions.
- Counselling documents.
- Discharge certificates.

---

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Django 6.0.5 |
| Database | PostgreSQL |
| Database Driver | psycopg2-binary |
| Application Server | Gunicorn |
| Containerization | Docker |
| PDF Generation | ReportLab |
| Image Processing | Pillow |
| Environment Variables | python-dotenv |
| Frontend | Django Templates, HTML, CSS and JavaScript |

---

## Project Architecture

The application follows a modular Django architecture.

```text
                  Client / Browser
                         |
                         v
                  Django Application
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Accounts       Dashboard       Patients
          |              |              |
          +--------------+--------------+
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Medicine       Services        Invoices
          |              |              |
          +--------------+--------------+
                         |
                         v
                     Payments
                         |
                         v
                    PostgreSQL
                         |
                         v
                  PDF Generation
```

### Django Applications

| Application | Responsibility |
|---|---|
| `accounts` | Authentication and user registration |
| `dashboard` | Application dashboard |
| `patients` | Patient records and admissions |
| `medicine` | Medicine management |
| `services` | Service management |
| `invoices` | Invoice generation and billing calculations |
| `payments` | Payment ledger and PDF reports |
| `invoice_app` | Main Django project configuration |

---

## Project Structure

```text
django-app/
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── dashboard/
│   ├── migrations/
│   ├── views.py
│   └── urls.py
│
├── patients/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── medicine/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── services/
│   ├── migrations/
│   └── models.py
│
├── invoices/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── payments/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── invoice_app/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── templates/
├── static/
├── staticfiles/
├── media/
│
├── documents/
│
├── Dockerfile
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Prerequisites

Ensure the following software is installed:

- Python 3.12
- PostgreSQL
- Git
- Docker (optional, for containerized deployment)

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Adicse99/django-app.git

cd django-app
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv

venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
SECRET_KEY=your-django-secret-key

DEBUG=True

DB_NAME=invoice_db
DB_USERNAME=postgres
DB_PASS=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Never commit your actual `.env` file or production credentials to GitHub.

### 5. Configure PostgreSQL

Create the application database:

```sql
CREATE DATABASE invoice_db;
```

Ensure that the PostgreSQL user has the necessary permissions to access and modify the database.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to configure the administrator account.

### 8. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

---

## Database Configuration

The application uses PostgreSQL as its primary relational database.

The database connection is configured through environment variables.

| Variable | Description |
|---|---|
| `DB_NAME` | PostgreSQL database name |
| `DB_USERNAME` | Database username |
| `DB_PASS` | Database password |
| `DB_HOST` | Database hostname |
| `DB_PORT` | PostgreSQL port |
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Django debug configuration |

---

## Running the Application

Once the installation and database configuration are complete:

```bash
python manage.py runserver
```

### Available Modules

| Module | URL |
|---|---|
| Dashboard | `/` |
| Admin | `/admin/` |
| Accounts | `/accounts/` |
| Patients | `/patients/` |
| Medicine | `/medicines/` |
| Invoices | `/invoices/` |
| Payments | `/payments/` |

Authentication endpoints:

- `/accounts/signup/`
- `/accounts/login/`
- `/accounts/logout/`

Patient ledger:

```text
/payments/ledger/<patient_id>/
```

PDF ledger:

```text
/payments/ledger/<patient_id>/pdf/
```

---

## Docker Deployment

The repository includes a Dockerfile for containerizing the Django application.

### Build Docker Image

```bash
docker build -t patient-invoice-management .
```

### Run Docker Container

```bash
docker run -d \
  --name patient-invoice-app \
  -p 8443:8443 \
  --env-file .env \
  patient-invoice-management
```

The application is configured to run using Gunicorn on port `8443`.

Access the application at:

http://localhost:8443/

**Note:** PostgreSQL must be accessible from the Docker container. When running PostgreSQL on the host machine, configure `DB_HOST` appropriately rather than using `localhost` inside the container.

For production deployments, database migrations should be executed as a separate deployment step rather than during every container image build.

---

## Invoice Calculation Workflow

The invoice management module supports automatic billing calculations.

An invoice can include:

1. Monthly patient donation.
2. Additional service charges.
3. Medicine charges.
4. Previous outstanding balance.
5. Amount received.

### Invoice Calculation

```text
Current Invoice Total =
    Monthly Donation
    + Service Charges
    + Medicine Charges
```

```text
Outstanding Due =
    Current Invoice Total
    + Previous Outstanding Due
    - Amount Received
```

Invoice particulars support:

- Quantity.
- Rate.
- Discount percentage.
- Calculated amount.

Invoice numbers are automatically generated in the format:

```text
INV00001
INV00002
INV00003
```

Patient IDs follow the format:

```text
PAT00001
PAT00002
PAT00003
```

---

## PDF Generation

The application uses ReportLab for PDF document generation.

PDF functionality is used for generating patient financial ledger reports.

---

## Security Considerations

Before deploying to production, ensure the following:

- Set `DEBUG=False`.
- Use a strong and unique Django `SECRET_KEY`.
- Configure `ALLOWED_HOSTS` with trusted domain names.
- Store database credentials securely.
- Configure HTTPS/SSL.
- Protect uploaded patient documents from unauthorized access.
- Configure appropriate authentication and authorization permissions.
- Back up the PostgreSQL database regularly.
- Avoid committing environment files and sensitive information.
- Review Django's production deployment checklist.

---

## Future Enhancements

Potential improvements for future releases include:

- Role-based access control.
- Advanced dashboard analytics.
- Patient admission and discharge reports.
- Automated invoice PDF generation.
- Payment receipt generation.
- Payment gateway integration.
- Automated payment reminders.
- Advanced financial reporting.
- Audit logs and activity tracking.
- Automated database backups.
- CI/CD pipeline integration.
- Cloud deployment and monitoring.

---

## Contribution

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Commit and push your changes.
5. Submit a Pull Request.

---

## License

No explicit open-source license is currently specified in the repository.

Please contact the repository owner for permission before redistributing or using the project commercially.

---

## Author

**Adiron Gunin**

GitHub: https://github.com/Adicse99

Repository: https://github.com/Adicse99/django-app
