from db_setup import get_connection
def log_audit(account_no,activity):
    conn = get_connection()
    cursor = conn.cursor()

    query = """Insert into audit_log(account_no,activity) 
        values(%s,%s)
        """
    values = (account_no,activity)

    cursor.execute(query,values)
    conn.commit()

    cursor.close()
    conn.close() 


if __name__ == "__main__":
    log_audit()



