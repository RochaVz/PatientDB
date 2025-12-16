This is a comprehensive, professional `README.md` file you can use for your Git repository. It explains the project's purpose, structure, setup, and the steps for creating the standalone executable.

---

# PatientDB: Patient Management System (MySQL + Tkinter)

## 🏥 Project Overview

**PatientDB** is a desktop application developed in Python using the **Tkinter** framework for the Graphical User Interface (GUI) and **MySQL** for data persistence. The project is designed to manage patient records efficiently, demonstrating best practices for separating data access (DAO), model objects (Patient), and the user interface (GUI).

The application also includes a robust database connection pool for efficient resource management and an export feature for data reporting.

## ✨ Key Features

*   **CRUD Operations:** Complete **C**reate, **R**ead, **U**pdate, and **D**elete functionality for patient records.
*   **Intuitive GUI (Tkinter):** User-friendly interface for data entry and table viewing.
*   **Specialized Widgets:** Uses `tkcalendar` for Date of Birth and `ttk.Combobox` for Blood Group to ensure data quality.
*   **Database Connection Pooling:** Implements `mysql.connector.pooling` for efficient and secure connection management.
*   **Data Abstraction (DAO):** Follows the Data Access Object pattern for clean separation of business logic and database operations.
*   **Data Export:** Capability to export all patient records to a formatted **TXT** report file.
*   **Standalone Distribution:** Can be packaged into a single `.exe` file using PyInstaller for easy sharing.

## 🛠️ Technology Stack

*   **Language:** Python 3.x
*   **GUI:** `tkinter` / `ttk`
*   **Database:** MySQL
*   **Database Connector:** `mysql-connector-python-pooling`
*   **Configuration:** `python-dotenv` (for secure credential management)
*   **External Widgets:** `tkcalendar`
*   **Packaging:** `PyInstaller`

## 📂 Project Structure

The project follows a modular structure for maintainability:

```
PatientDB/
├── .env                       # Database credentials (NOT committed to Git)
├── connection.py              # Handles connection pooling and DB context management
├── patient.py                 # The Patient Model class
├── patient_dao.py             # Data Access Object (handles all SQL logic)
├── patient_gui.py             # The Main Tkinter GUI application
├── patient_db_app.py          # Simple CLI application (for testing)
└── patient_db.sql             # SQL script to set up the database (suggested)
```

## ⚙️ Setup and Installation

### 1. Database Setup (MySQL)

You must have a running MySQL server. Execute the following SQL (or similar) to create the database and table:

```sql
-- Create Database
CREATE DATABASE IF NOT EXISTS patient_db;
USE patient_db;

-- Create Patient Table
CREATE TABLE IF NOT EXISTS patient (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    `last name` VARCHAR(100),
    mrn VARCHAR(20) UNIQUE NOT NULL,
    date_of_birth DATE,
    blood_group VARCHAR(5),
    phone_number VARCHAR(50)
);
```

### 2. Python Environment

It is highly recommended to use a virtual environment:

```bash
# Create and activate environment
python -m venv .venv
source .venv/bin/activate  # On Linux/macOS
.venv\Scripts\activate     # On Windows
```

### 3. Install Dependencies

Install all required Python packages:

```bash
pip install mysql-connector-python-pooling python-dotenv tkcalendar
```

### 4. Configuration File (`.env`)

For security, database credentials are not hardcoded. Create a file named **`.env`** in the root directory and populate it with your settings:

```env
# .env file
DB_DATABASE=patient_db
DB_USER=root
DB_PASSWORD=admin # CHANGE THIS TO YOUR PASSWORD
DB_HOST=localhost
DB_PORT=3306
```

## ▶️ Usage

### Running the GUI Application

This is the primary way to interact with the system:

```bash
python patient_gui.py
```

### Running the CLI Application (Optional)

A simple console application for testing database functions:

```bash
python patient_db_app.py
```

## 📦 Creating a Standalone Executable (.exe)

To share the application with colleagues who do not have Python installed, use **PyInstaller**.

### 1. Install PyInstaller

```bash
pip install pyinstaller
```

### 2. Build the Executable

Use the following command to bundle the main application (`patient_gui.py`) and include the necessary external files (`.env` for credentials and any hidden dependencies like `tkcalendar`).

```bash
pyinstaller --onefile --add-data ".env:." patient_gui.py
```

### 3. Distribution

The final executable (`patient_gui.exe`) will be located in the **`dist`** folder. You can share this single file.

**Note:** The shared file only contains the client. The MySQL Server must still be running and accessible (via the network or locally) for the application to connect to the database.

## 🤝 Contributing

Feel free to fork the repository, submit pull requests, or open issues for bugs and feature suggestions!

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details (you may need to create a LICENSE file if you want to be formal).
