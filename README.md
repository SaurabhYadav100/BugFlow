# BugFlow – Intelligent Software Defect Tracking System with Resolution Assistance

BugFlow is a Python-based web application designed to help software development teams track, manage, and monitor software defects throughout the development lifecycle.   
This project determine by Infosys during internship.  
It is Python-based Full-Stack web application.

## Features

- User authentication and role-based access control
- Create, update, delete, and track software defects
- Issue prioritization and status management
- Project and sprint management
- Defect tracking dashboard and analytics
- Activity monitoring and reporting
- CI/CD workflow integration
- Monthly reports

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Database:** PostgreSQL
- **Version Control:** Git and GitHub

## Project Structure

```text
BugFlow/
├── accounts/
├── dashboard/
├── issues/
├── projects/
├── config/
├── templates/
├── static/
├── manage.py
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SaurabhYadav100/BugFlow.git
cd BugFlow
```

### 2. Create a virtual environment

```bash
python -m venv myvenv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\myvenv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure your Django secret key, database credentials, and other required settings.

Do not upload your `.env` file to GitHub.

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

Saurabh Yadav