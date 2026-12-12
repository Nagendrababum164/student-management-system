# Student Management System – AWS Three-Tier Architecture

A web-based Student Management System built using Python Flask and designed around a three-tier architecture on Amazon Web Services (AWS).

## Project Overview

The Student Management System allows users to manage student information through a simple web interface. It is designed to demonstrate how a web application can be structured into presentation, application, and database layers using AWS cloud services.

## Architecture

The project follows a three-tier architecture:

1. **Presentation Tier:** HTML, CSS and JavaScript frontend.
2. **Application Tier:** Python Flask backend hosted on Amazon EC2.
3. **Database Tier:** Amazon RDS with MySQL for persistent data storage.

An Application Load Balancer (ALB) distributes incoming HTTP traffic to the application tier.

### AWS Architecture Components

- Amazon VPC
- Public and private subnets
- Internet Gateway
- NAT Gateway
- Application Load Balancer
- Amazon EC2
- Amazon RDS – MySQL
- Security Groups
- IAM Roles

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | MySQL |
| Cloud Platform | AWS |
| Version Control | Git, GitHub |

## Application Features

- Add student records
- View student records
- Update student information
- Delete student records

*Features are implemented progressively as the project develops.*

## Project Structure

```text
student-management-system/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Run the Application Locally

### 1. Clone the repository

```bash
git clone https://github.com/Nagendrababum164/student-management-system.git
```

### 2. Navigate to the project directory

```bash
cd student-management-system
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 6. Start the application

```bash
py app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

## AWS Deployment Plan

The application is designed for deployment using the following AWS architecture:

- ALB in public subnets.
- Flask application on EC2 in private application subnets.
- MySQL database in private database subnets.
- NAT Gateway for outbound connectivity from private application subnets.
- Security Groups to control