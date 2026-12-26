# Loan Management System

A Python web application built with **Streamlit** and **MySQL** to manage, visualize, and track loan records. Developed as a group project by **2nd Year (3rd Semester), Section A, B.Tech CSE** students at **SAIT**.

## Features
- Stores loan data in a MySQL database (`Loan_management_system_db`) with automatic table creation (`loans`).
- Interactive **Streamlit** dashboard showing loan type breakdown charts and database records.
- Modular codebase separating database operations, user input handling, and the main UI.

## Tech Stack
- **Language:** Python
- **Frontend / Dashboard:** Streamlit 
- **Database:** MySQL (`mysql-connector-python`)

## Project Structure
```text
Loan_management_System_Project/
├── database.py         # MySQL connection and table creation
├── main_app.py         # Streamlit dashboard and data visualization
├── user_input.py       # User input handling
├── requirements.txt    # Python dependencies
└── .gitignore          # Ignored local/environment files
```

## Setup & How to Run

### 1. Clone the repository
```bash
git clone https://github.com/ayush27-cs/Loan_management_System_Project.git
cd Loan_management_System_Project
```

### 2. Create and activate a virtual environment
- **Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
- **Mac / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database
1. Make sure MySQL is installed and running on your system.
2. Create a database named `Loan_management_system_db`:
   ```sql
   CREATE DATABASE Loan_management_system_db;
   ```
3. Open `database.py` and update the connection details with your local MySQL credentials:
   ```python
   port=3307,  # Change to 3306 if your MySQL uses the default port
   password="Your Password",
   ```

### 5. Run the application
```bash
streamlit run main_app.py
```

## Team Members & Work Distribution
**B.Tech CSE — 2nd Year (3rd Semester), Section A | SAIT**

| Name | Enrollment Number | Role / Contribution |
| :--- | :--- | :--- |
| **Ayush Singh Thakur** (`ayush27-cs`) | `0873CS250137` | Coding and other resources |
| **Aaditya Prasad**  (Aaditya Bari)| `0873CS2501002` | Database connection |
| **Anmol Meghawat** | `0873CS2501024` | Idea pitching |

## Acknowledgement & AI Usage
The virtual environment setup, MySQL database connection, project structure, and core implementation were completed independently by our team. Limited assistance from AI was used only while exploring and implementing a few **Streamlit** features.
