
from database import get_connection


def register_asset():
    asset_name = input("Enter asset name: ")
    category = input("Enter category: ")
    serial_number = input("Enter serial number: ")
    quantity = int(input("Enter quantity: "))
    description = input("Enter description: ")

    # Keep your existing database insertion logic here
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO equipment
        (asset_name, category, serial_number, quantity, description)
        VALUES (?, ?, ?, ?, ?)
    """, (asset_name, category, serial_number, quantity, description))

    conn.commit()
    conn.close()
    return True


def get_all_assets():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM equipment")
    assets = cursor.fetchall()

    conn.close()
    return assets


def get_asset_by_id(asset_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM equipment WHERE id = ?",
        (asset_id,)
    )

    asset = cursor.fetchone()
    
    conn.close()
    return asset
def view_assets():
    print("VIEW ASSETS FUNCTION IS RUNNING")

    assets = get_all_assets()

    print("Total assets:", len(assets))

    if not assets:
        print("No assets found!")
        return

    for asset in assets:
        print("--------------------------------")
        print(f"Asset ID: {asset['id']}")
        print(f"Asset Name: {asset['asset_name']}")
        print(f"Category: {asset['category']}")
        print(f"Serial Number: {asset['serial_number']}")
        print(f"Quantity: {asset['quantity']}")
        print(f"Description: {asset['description']}")

def update_asset(asset_id, asset_name, category, serial_number, quantity, description):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE equipment
        SET asset_name = ?, category = ?, serial_number = ?,
            quantity = ?, description = ?
        WHERE id = ?
    """, (asset_name, category, serial_number, quantity, description, asset_id))

    conn.commit()
    conn.close()
    return True


def delete_asset(asset_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM equipment WHERE id = ?",
        (asset_id,)
    )

    conn.commit()
    conn.close()
    return True


def checkout_asset(equipment_id, borrower_name, checkout_date, user_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO checkout_records
        (equipment_id, user_id, borrower_name, checkout_date)
        VALUES (?, ?, ?, ?)
    """, (equipment_id, user_id, borrower_name, checkout_date))

    cursor.execute("""
        UPDATE equipment
        SET status = 'Checked Out'
        WHERE id = ?
    """, (equipment_id,))

    conn.commit()
    conn.close()
    return True


def return_asset(record_id, return_date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT equipment_id FROM checkout_records
        WHERE id = ?
    """, (record_id,))

    record = cursor.fetchone()

    if record is None:
        conn.close()
        return False

    cursor.execute("""
        UPDATE checkout_records
        SET return_date = ?, status = 'Returned'
        WHERE id = ?
    """, (return_date, record_id))

    cursor.execute("""
        UPDATE equipment
        SET status = 'Available'
        WHERE id = ?
    """, (record["equipment_id"],))

    conn.commit()
    conn.close()
    return True


def get_checkout_records():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM checkout_records")
    records = cursor.fetchall()

    conn.close()
    return records



def update_maintenance(asset_id, maintenance_date, description, status="Pending"):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS maintenance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_id INTEGER,
            maintenance_date TEXT,
            description TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    cursor.execute("""
        INSERT INTO maintenance
        (asset_id, maintenance_date, description, status)
        VALUES (?, ?, ?, ?)
    """, (asset_id, maintenance_date, description, status))

    conn.commit()
    conn.close()
    return True