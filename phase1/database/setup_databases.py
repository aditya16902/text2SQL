"""
Database Setup Script
Creates databases and populates them with sample data
Run this after creating your RDS instance and updating .env
"""

import os
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration from .env
DB_CONFIG = {
    'host': os.getenv('RDS_HOST'),
    'port': int(os.getenv('RDS_PORT', 5432)),
    'user': os.getenv('RDS_USER'),
    'password': os.getenv('RDS_PASSWORD'),
    'database': os.getenv('RDS_DATABASE', 'postgres')
}

DATABASES = ['sales_db', 'marketing_db', 'operations_db']

def create_databases():
    """Create the three databases if they don't exist"""
    print("\n" + "="*60)
    print("CREATING DATABASES")
    print("="*60)
    
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = True
        cursor = conn.cursor()
        
        for db_name in DATABASES:
            cursor.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (db_name,)
            )
            if not cursor.fetchone():
                cursor.execute(sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier(db_name)
                ))
                print(f"✓ Created database: {db_name}")
            else:
                print(f"✓ Database exists: {db_name}")
        
        cursor.close()
        conn.close()
        print("\n✓ All databases ready!\n")
        return True
        
    except Exception as e:
        print(f"\n✗ Error: {e}\n")
        return False


def execute_schema(db_name, schema_file):
    """Execute SQL schema file"""
    try:
        config = DB_CONFIG.copy()
        config['database'] = db_name
        
        conn = psycopg2.connect(**config)
        cursor = conn.cursor()
        
        with open(schema_file, 'r') as f:
            cursor.execute(f.read())
        
        conn.commit()
        cursor.close()
        conn.close()
        print(f"✓ Schema created for {db_name}")
        return True
        
    except Exception as e:
        print(f"✗ Error in {db_name}: {e}")
        return False


def populate_sales_db():
    """Populate sales_db with sample data"""
    config = DB_CONFIG.copy()
    config['database'] = 'sales_db'
    
    try:
        conn = psycopg2.connect(**config)
        cursor = conn.cursor()
        
        # Customers
        customers = [
            ('John', 'Doe', 'john.doe@email.com', '555-0101', '123 Main St', 'New York', 'NY', '10001'),
            ('Jane', 'Smith', 'jane.smith@email.com', '555-0102', '456 Oak Ave', 'Los Angeles', 'CA', '90001'),
            ('Mike', 'Johnson', 'mike.j@email.com', '555-0103', '789 Pine Rd', 'Chicago', 'IL', '60601'),
            ('Sarah', 'Williams', 'sarah.w@email.com', '555-0104', '321 Elm St', 'Houston', 'TX', '77001'),
            ('David', 'Brown', 'david.b@email.com', '555-0105', '654 Maple Dr', 'Phoenix', 'AZ', '85001'),
            ('Emily', 'Davis', 'emily.d@email.com', '555-0106', '987 Cedar Ln', 'Philadelphia', 'PA', '19101'),
            ('Chris', 'Miller', 'chris.m@email.com', '555-0107', '147 Birch Ave', 'San Antonio', 'TX', '78201'),
            ('Lisa', 'Wilson', 'lisa.w@email.com', '555-0108', '258 Spruce St', 'San Diego', 'CA', '92101'),
            ('Tom', 'Moore', 'tom.m@email.com', '555-0109', '369 Ash Rd', 'Dallas', 'TX', '75201'),
            ('Anna', 'Taylor', 'anna.t@email.com', '555-0110', '741 Fir Dr', 'San Jose', 'CA', '95101'),
        ]
        cursor.executemany(
            "INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            customers
        )
        
        # Products
        products = [
            ('Laptop Pro 15"', 'Electronics', 1299.99, 50, 'High-performance laptop'),
            ('Wireless Mouse', 'Electronics', 29.99, 200, 'Ergonomic wireless mouse'),
            ('USB-C Hub', 'Electronics', 49.99, 150, '7-in-1 USB-C hub'),
            ('Office Chair', 'Furniture', 299.99, 75, 'Ergonomic office chair'),
            ('Standing Desk', 'Furniture', 499.99, 40, 'Adjustable standing desk'),
            ('Keyboard', 'Electronics', 149.99, 100, 'Mechanical keyboard'),
            ('Monitor 27"', 'Electronics', 349.99, 60, '4K monitor'),
            ('Desk Lamp', 'Furniture', 39.99, 120, 'LED desk lamp'),
            ('Webcam HD', 'Electronics', 79.99, 90, '1080p webcam'),
            ('Laptop Stand', 'Accessories', 34.99, 180, 'Aluminum stand'),
        ]
        cursor.executemany(
            "INSERT INTO products (product_name, category, price, stock_quantity, description) VALUES (%s, %s, %s, %s, %s)",
            products
        )
        
        # Orders (simplified - 10 orders)
        orders = [(i, 100.00 + (i * 50), 'completed', f'Address {i}') for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO orders (customer_id, total_amount, status, shipping_address) VALUES (%s, %s, %s, %s)",
            orders
        )
        
        # Order items (1 item per order for simplicity)
        order_items = [(i, i, 1, 100.00, 100.00) for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal) VALUES (%s, %s, %s, %s, %s)",
            order_items
        )
        
        # Payments
        payments = [(i, 'credit_card', 100.00 + (i * 50), 'completed') for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO payments (order_id, payment_method, amount, status) VALUES (%s, %s, %s, %s)",
            payments
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✓ sales_db populated")
        return True
        
    except Exception as e:
        print(f"✗ Error populating sales_db: {e}")
        return False


def populate_marketing_db():
    """Populate marketing_db with sample data"""
    config = DB_CONFIG.copy()
    config['database'] = 'marketing_db'
    
    try:
        conn = psycopg2.connect(**config)
        cursor = conn.cursor()
        
        # Campaigns
        campaigns = [
            ('Summer Sale 2024', 'email', '2024-06-01', '2024-06-30', 5000.00, 'completed', 'Summer campaign'),
            ('Back to School', 'social_media', '2024-08-01', '2024-09-15', 8000.00, 'completed', 'BTS campaign'),
            ('Black Friday', 'multi_channel', '2024-11-20', '2024-11-30', 15000.00, 'completed', 'Black Friday'),
            ('New Year Launch', 'email', '2025-01-01', '2025-01-31', 6000.00, 'active', 'New year'),
            ('Spring Sale', 'social_media', '2025-03-01', '2025-03-31', 7000.00, 'planned', 'Spring'),
            ('Loyalty Program', 'email', '2024-07-01', '2024-12-31', 10000.00, 'active', 'Loyalty'),
            ('Holiday Special', 'multi_channel', '2024-12-01', '2024-12-25', 12000.00, 'completed', 'Holiday'),
            ('Flash Sale', 'social_media', '2024-10-15', '2024-10-17', 3000.00, 'completed', 'Flash'),
            ('Product Launch', 'email', '2024-09-01', '2024-09-30', 4500.00, 'completed', 'Launch'),
            ('Year End', 'multi_channel', '2024-12-26', '2024-12-31', 8000.00, 'completed', 'Year end'),
        ]
        cursor.executemany(
            "INSERT INTO campaigns (campaign_name, campaign_type, start_date, end_date, budget, status, description) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            campaigns
        )
        
        # Leads (10 leads)
        leads = [
            (f'Lead{i}', f'Person{i}', f'lead{i}@email.com', f'555-020{i}', 'Google Ads', 'new')
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO leads (first_name, last_name, email, phone, source, status) VALUES (%s, %s, %s, %s, %s, %s)",
            leads
        )
        
        # Email metrics (10 records)
        metrics = [(i, 1000*i, 200*i, 50*i, 10*i, 5*i, '2024-06-15') for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO email_metrics (campaign_id, sent_count, open_count, click_count, bounce_count, unsubscribe_count, metric_date) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            metrics
        )
        
        # Ad spend (10 records)
        ad_spend = [(i, 'Facebook', '2024-06-15', 500.00*i, 10000*i, 500*i) for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO ad_spend (campaign_id, platform, spend_date, amount, impressions, clicks) VALUES (%s, %s, %s, %s, %s, %s)",
            ad_spend
        )
        
        # Conversions (10 records)
        conversions = [(i, i, '2024-06-20', 'purchase', 100.00*i) for i in range(1, 11)]
        cursor.executemany(
            "INSERT INTO conversions (campaign_id, lead_id, conversion_date, conversion_type, conversion_value) VALUES (%s, %s, %s, %s, %s)",
            conversions
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✓ marketing_db populated")
        return True
        
    except Exception as e:
        print(f"✗ Error populating marketing_db: {e}")
        return False


def populate_operations_db():
    """Populate operations_db with sample data"""
    config = DB_CONFIG.copy()
    config['database'] = 'operations_db'
    
    try:
        conn = psycopg2.connect(**config)
        cursor = conn.cursor()
        
        # Suppliers
        suppliers = [
            (f'Supplier {i}', f'Contact {i}', f'supplier{i}@email.com', f'555-100{i}', f'Address {i}', f'City {i}', 'USA')
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO suppliers (supplier_name, contact_person, email, phone, address, city, country) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            suppliers
        )
        
        # Warehouses
        warehouses = [
            (f'Warehouse {i}', f'Location {i}', 10000*i, f'Manager {i}', f'555-200{i}')
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO warehouses (warehouse_name, location, capacity, manager_name, phone) VALUES (%s, %s, %s, %s, %s)",
            warehouses
        )
        
        # Inventory
        inventory = [
            (i, f'Product {i}', f'SKU-{i:03d}', 100*i, 10)
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO inventory (warehouse_id, product_name, sku, quantity, reorder_level) VALUES (%s, %s, %s, %s, %s)",
            inventory
        )
        
        # Shipments
        shipments = [
            (i, f'ORD-{i:04d}', '2024-12-01', '2024-12-05', 'FedEx', f'TRK{i:06d}', 'delivered', f'Address {i}')
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO shipments (warehouse_id, order_reference, shipment_date, delivery_date, carrier, tracking_number, status, destination_address) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            shipments
        )
        
        # Returns
        returns = [
            (i, '2024-12-08', 'Defective', 'approved', 100.00*i, i)
            for i in range(1, 11)
        ]
        cursor.executemany(
            "INSERT INTO returns (shipment_id, return_date, reason, status, refund_amount, warehouse_id) VALUES (%s, %s, %s, %s, %s, %s)",
            returns
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✓ operations_db populated")
        return True
        
    except Exception as e:
        print(f"✗ Error populating operations_db: {e}")
        return False


def main():
    print("\n" + "="*60)
    print("TEXT2SQL - DATABASE SETUP")
    print("="*60)
    
    # Validate .env
    if not DB_CONFIG['host'] or 'your-rds' in DB_CONFIG['host']:
        print("\n✗ Error: Please update .env with your RDS endpoint")
        print("  Run: nano .env")
        return
    
    # Create databases
    if not create_databases():
        return
    
    # Create schemas
    print("="*60)
    print("CREATING SCHEMAS")
    print("="*60)
    execute_schema('sales_db', 'sales_schema.sql')
    execute_schema('marketing_db', 'marketing_schema.sql')
    execute_schema('operations_db', 'operations_schema.sql')
    
    # Populate data
    print("\n" + "="*60)
    print("POPULATING DATA")
    print("="*60)
    populate_sales_db()
    populate_marketing_db()
    populate_operations_db()
    
    print("\n" + "="*60)
    print("✓ SETUP COMPLETE!")
    print("="*60)
    print("\nDatabases ready:")
    print("  - sales_db")
    print("  - marketing_db")
    print("  - operations_db")
    print("\n")


if __name__ == "__main__":
    main()
