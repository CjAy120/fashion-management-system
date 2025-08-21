import sqlite3

def connect():
    return sqlite3.connect("fashiondb.db")


def verify_user(id, password, role):
    try:
        db = connect()
        cursor = db.cursor()
        query = "SELECT * FROM users WHERE id = ? AND password = ? AND role = ?"
        values = (id, password, role)
        cursor.execute(query, values)
        return cursor.fetchone()
    except Exception as err:
        print("Database error:", err)
        return None

def add_customer(id, fn, ln, contact, address, chest, topLength, aroundArm, sleeve, wrist, waist, trousers,thighs, seat):
    try:
        db = connect()
        cursor = db.cursor()
        query = "INSERT INTO customer (customer_id, customerFN, customerLN, contact, address, chest, top_length, around_arm, sleeve, wrist, waist, trouser_length, thighs, seat) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
        values = (id, fn, ln, contact, address, chest, topLength, aroundArm, sleeve, wrist, waist, trousers,thighs, seat)
        cursor.execute(query, values)
        db.commit()
        return True
    except Exception as  e:
        print("Error:", e)
        return False
    finally:
        db.close()

def add_product(id, name, description, brand):
    try:
        db = connect()
        cursor = db.cursor()
        query = "INSERT INTO product (product_id, product_name, description, brand)VALUES(?, ?, ?, ?)"
        values = (id, name, description, brand)
        cursor.execute(query, values)
        db.commit()
        return True
    except Exception as e:
        print("Error:", e)
        return False
    finally:
        db.close()

def get_all_customers():
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT customer_id, customerFN || ' ' || customerLN FROM customer")
        return cursor.fetchall()
    except Exception as e:
        print("Error:", e)
        return []
    finally:
        db.close()

def get_customer_by_name(full_name):
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("""
            SELECT customer_id, customerFN, customerLN, contact FROM customer
            WHERE customerFN || ' ' || customerLN = ?
        """, (full_name,))
        return cursor.fetchone()
    except Exception as e:
        print("Error:", e)
        return None
    finally:
        db.close()

def get_all_products():
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT product_id, product_name FROM product")
        return cursor.fetchall()
    except Exception as e:
        print("Error:", e)
        return []
    finally:
        db.close()

def get_product_by_name(name):
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM product WHERE product_name = ?", (name,))
        return cursor.fetchone()
    except Exception as e:
        print("Error:", e)
        return None
    finally:
        db.close()

def add_order(product_id, customer_id, quantity, date, status):
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("""
        INSERT INTO orders (product_id, customer_id, quantity, orderDate, status)VALUES(?, ?, ?, ?, ?)
        """, (product_id, customer_id, quantity, date, status))
        db.commit()
        return True
    except Exception as e:
        print("Error:", e)
        return False
    finally:
        db.close()

def add_staff(id,fn,ln,contact,address):
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("INSERT INTO staff (staff_Id, staff_Fn, staff_Ln, staff_contact, staff_address) VALUES (?, ?, ?, ?, ?)", (id, fn, ln, contact,address))
        db.commit()
        return True
    except Exception as e:
        print("Error:", e)
        return False
    finally:
        db.close()