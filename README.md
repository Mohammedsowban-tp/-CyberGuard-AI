# 🛡️ CyberGuard AI
### Android Malware Detection and Blockchain-Based Audit System

CyberGuard AI is a final-year B.Tech team project focused on Android application malware detection and security analysis.

The platform combines machine learning-based Android application analysis with a blockchain-inspired audit mechanism to support application integrity and traceability.

It provides separate interfaces for administrators, developers, and users through a Flask-based web application.

---

## 🎯 Project Objectives

- Analyse Android application permissions for security assessment.
- Apply machine learning techniques to support Android malware detection.
- Provide an interface for developers to submit Android applications for analysis.
- Allow administrators to manage data preprocessing, feature analysis, and model classification.
- Maintain application-related audit records through a blockchain-inspired mechanism.
- Provide users with access to application information and safety ratings.

---

## ✨ Features

### 1. Machine Learning-Based Malware Detection
- Uses an XGBoost-based machine learning model.
- Supports Android application permission analysis.
- Provides application classification functionality.

### 2. Admin Portal
- Administrator login.
- Data loading and preprocessing.
- Feature analysis.
- Model classification and training functionality.
- Performance visualisation.

### 3. Developer Portal
- Developer registration and login.
- Application registration and submission.
- APK submission workflow.
- Access to application-related information.

### 4. User Portal
- User registration and login.
- Application catalogue.
- Application information and safety ratings.

### 5. Blockchain-Inspired Audit Mechanism
- Maintains application-related audit records.
- Includes a ledger interface.
- Uses application-related hash information for integrity and traceability.

---

## 🧰 Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Database | MySQL |
| Machine Learning | XGBoost, Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn |
| Security | Cryptography |
| Frontend | HTML, CSS, JavaScript |
| Configuration | Python Dotenv |

---

## 🏗️ Project Architecture

The application follows a Flask-based web architecture.

- **Frontend:** HTML templates, CSS stylesheets, and JavaScript.
- **Backend:** Python and Flask application logic.
- **Database:** MySQL for application data.
- **Machine Learning:** XGBoost model and Python machine learning libraries.
- **Audit Mechanism:** Blockchain-inspired application audit records.

---

## 📁 Project Structure

The following structure represents the application files in the original project, with sensitive and local-only files excluded from the public repository.

```text
android_malware/
│
├── database/
│   └── android_malware.sql       # Original SQL dump (excluded)
│
├── sample/
│   ├── app.apk                  # Excluded
│   └── sample images
│
├── static/
│   ├── css/
│   │   ├── glass.css
│   │   └── style.css
│   │
│   ├── dataset/
│   │   └── datafile.csv
│   │
│   ├── img/
│   │   └── Project images and assets
│   │
│   ├── js/
│   │   └── theme.js
│   │
│   ├── upload/                  # Local uploaded files excluded
│   │
│   ├── AndroMal.pkl
│   ├── appchain.json
│   ├── graph1.png
│   ├── graph2.png
│   ├── graph3.png
│   ├── graph4.png
│   ├── graph6.png
│   ├── graph7.png
│   ├── graph8.png
│   ├── graph10.png
│   ├── graph11.png
│   ├── graph12.png
│   ├── graph13.png
│   ├── graph14.png
│   ├── key.txt                   # Excluded
│   └── prehash.txt
│
├── templates/
│   ├── add_app.html
│   ├── admin.html
│   ├── admin1.html
│   ├── admin2.html
│   ├── adminx.html
│   ├── classify.html
│   ├── dev_home.html
│   ├── feature.html
│   ├── index.html
│   ├── load_data.html
│   ├── login.html
│   ├── login_app.html
│   ├── login_user.html
│   ├── preprocess.html
│   ├── register.html
│   ├── reg_app.html
│   ├── userhome.html
│   ├── view_apps.html
│   ├── view_apps2.html
│   ├── view_apps3.html
│   └── view_block.html
│
├── Android_Permission.csv
├── main.py
├── check_tables.py
├── test_db.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── QUICKSTART.md
└── README.md
```

*Note: The exact files committed to GitHub depend on the final security and dataset checks. The original SQL dump, private environment file, APKs, and local upload contents are not intended for public publication.*

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.8 or later
- MySQL 5.7+ or MariaDB 10.x
- Git
- MySQL Workbench or another MySQL client

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file in the project root using `.env.example` as a reference.

Example configuration:

```env
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=android_malware
SECRET_KEY=your_private_secret_key
```

Replace the example values with your own local database credentials and secret key.

**Important:** Never upload your `.env` file or expose database credentials publicly.

### 5. Configure the Database

Create the database in MySQL:

```sql
CREATE DATABASE android_malware;
```

The required database tables must also be created before launching the application.

The original SQL dump is excluded from the public repository pending a security review. A sanitized database setup file needs to be prepared separately.

### 6. Run the Application

From the project root:

```bash
python main.py
```

Open the application in your browser:

```text
http://localhost:5005
```

For additional setup information, see [QUICKSTART.md](QUICKSTART.md).

---

## 🖥️ Application Portals

The application includes the following interfaces:

| Portal | Route | Purpose |
|---|---|---|
| Home | `/` | Main application page |
| Admin Login | `/login` | Administrator access |
| Developer Login | `/login_app` | Developer access |
| User Login | `/login_user` | User access |
| Admin Dashboard | `/admin` | Administrative functions |
| Data Loading | `/load_data` | Dataset loading |
| Preprocessing | `/preprocess` | Data preprocessing |
| Feature Analysis | `/feature` | Feature analysis |
| Classification | `/classify` | Machine learning classification |
| Developer Dashboard | `/dev_home` | Developer functions |
| Application Registration | `/add_app` | Application submission |
| Blockchain Ledger | `/view_block` | Audit ledger interface |
| User Dashboard | `/userhome` | User functions |

---

## 👥 Project Team

CyberGuard AI was developed as a final-year academic team project by four members.

**Team Members and Contributions**

To be added after confirming each member's name and actual contribution.

---

## 🎓 Project Information

| Detail | Description |
|---|---|
| Project Name | CyberGuard AI |
| Project Domain | Android Malware Detection and Security |
| Project Type | Final-Year B.Tech Project |
| Team Size | 4 Members |