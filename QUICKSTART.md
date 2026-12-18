# CyberGuard AI — Quickstart Guide

CyberGuard AI is an Android malware detection and auditing platform that combines machine learning with blockchain-inspired audit records.

This guide explains how to prepare the development environment and run the application.

## 1. Prerequisites

- Python 3.8 or later
- MySQL 5.7+ or MariaDB 10.x
- Git
- MySQL Workbench or another MySQL client

## 2. Clone the Repository

Clone the repository and open the project directory:

```bash
git clone <repository-url>
cd <project-folder>
```

## 3. Install Dependencies

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create a local `.env` file in the project root using `.env.example` as a reference.

Configure the following values:

```env
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=android_malware
SECRET_KEY=your_private_secret_key
```

Replace the example values with your local configuration.

Never commit your `.env` file or share its credentials publicly.

## 5. Configure the Database

Create the database in MySQL:

```sql
CREATE DATABASE android_malware;
```

The database schema must also be imported before running the application.

**Note:** A sanitized, shareable database schema file will be provided separately. The original SQL dump is excluded from the public repository pending a security review.

## 6. Run the Application

From the project root, execute:

```bash
python main.py
```

The application runs at:

```text
http://localhost:5005
```

## 7. Project Technologies

- Python
- Flask
- MySQL
- XGBoost
- Scikit-learn
- Pandas and NumPy
- Matplotlib and Seaborn
- Cryptography
- HTML, CSS and JavaScript

---

Developed as a final-year academic project for Android malware analysis and auditing research.
