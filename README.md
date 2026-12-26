# Loan Management System

A Python web application built with **Streamlit** and **MySQL** to manage, visualize, and track loan records.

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
