import sqlite3
import os
import sys

# Create the path to the folder
db_path = os.path.join("SalesDB", "sales.db")

# This will now create 'sales.db' INSIDE the 'SalesDB' folder
conn = sqlite3.connect(db_path)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
if INTEGER PRIMARY KEY AUTOINCREMENT,
customer_name TEXT NOT NULL,
product_name TEXT NOT NULL,
quantity INTEGER NOT NULL,
price REAL NOT NULL,
total REAL NOT NULL
)
""")

cursor.execute("""
INSERT INTO orders (customer_name, product_name, quantity, price, total) VALUES
("John Doe", "Laptop", 1, 1000.00, 1000.00),
("Jane Smith", "Smartphone", 2, 500.00, 1000.00),
("Bob Johnson", "Tablet", 3, 200.00, 600.00),
("Alice Brown", "Wireless Mouse", 2, 25.50, 51.00),
("Charlie Davis", "Monitor", 1, 300.00, 300.00),
("Eva Green", "Mechanical Keyboard", 1, 75.00, 75.00),
("Frank White", "Noise-Canceling Headphones", 2, 150.00, 300.00),
("Grace Hall", "Smartwatch", 1, 250.00, 250.00),
("Henry Ford", "External Hard Drive", 3, 80.00, 240.00),
("Ivy King", "HD Webcam", 1, 60.00, 60.00),
("Jack Lee", "USB Flash Drive", 5, 15.00, 75.00),
("Karen Scott", "Laser Printer", 1, 200.00, 200.00),
("Leo Perez", "Gaming Chair", 1, 180.00, 180.00)
""")

conn.commit()
conn.close()