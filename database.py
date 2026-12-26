import mysql.connector
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="Your Password",
        database="Loan_management_system_db",
    )
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS loans (
            loan_id INT PRIMARY KEY,
            loan_type VARCHAR(50),
            borrower_name VARCHAR(100),
            principal FLOAT,
            remaining_balance FLOAT,
            interest_rate FLOAT,
            years INT,
            emi FLOAT,
            home_value FLOAT NULL,
            course_name VARCHAR(100) NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


def save_loan(loan_id, loan_type, borrower_name, principal, remaining_balance, interest_rate, years, emi, home_value=None, course_name=None):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO loans (
            loan_id, loan_type, borrower_name, principal,
            remaining_balance, interest_rate, years, emi,
            home_value, course_name
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            loan_type = VALUES(loan_type),
            borrower_name = VALUES(borrower_name),
            principal = VALUES(principal),
            remaining_balance = VALUES(remaining_balance),
            interest_rate = VALUES(interest_rate),
            years = VALUES(years),
            emi = VALUES(emi),
            home_value = VALUES(home_value),
            course_name = VALUES(course_name)
    """
    cursor.execute(query, (
        loan_id, loan_type, borrower_name, principal,
        remaining_balance, interest_rate, years, emi,
        home_value, course_name
    ))
    conn.commit()
    cursor.close()
    conn.close()


def get_all_loans():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM loans ORDER BY loan_id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows