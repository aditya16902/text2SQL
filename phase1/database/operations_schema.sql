-- ============================================================================
-- Operations Database Schema
-- ============================================================================
-- This database contains inventory, suppliers, shipments, and warehouse data

-- Suppliers table
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id SERIAL PRIMARY KEY,
    supplier_name VARCHAR(255) NOT NULL,
    contact_person VARCHAR(100),
    email VARCHAR(255),
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    country VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Warehouses table
CREATE TABLE IF NOT EXISTS warehouses (
    warehouse_id SERIAL PRIMARY KEY,
    warehouse_name VARCHAR(255) NOT NULL,
    location VARCHAR(255) NOT NULL,
    capacity INTEGER,
    manager_name VARCHAR(100),
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Inventory table
CREATE TABLE IF NOT EXISTS inventory (
    inventory_id SERIAL PRIMARY KEY,
    warehouse_id INTEGER NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) UNIQUE NOT NULL,
    quantity INTEGER DEFAULT 0,
    reorder_level INTEGER DEFAULT 10,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_warehouse_inventory FOREIGN KEY (warehouse_id) 
        REFERENCES warehouses(warehouse_id) ON DELETE CASCADE
);

-- Shipments table
CREATE TABLE IF NOT EXISTS shipments (
    shipment_id SERIAL PRIMARY KEY,
    warehouse_id INTEGER NOT NULL,
    order_reference VARCHAR(100),
    shipment_date DATE NOT NULL,
    delivery_date DATE,
    carrier VARCHAR(100),
    tracking_number VARCHAR(100),
    status VARCHAR(50) DEFAULT 'in_transit',
    destination_address TEXT,
    CONSTRAINT fk_warehouse_shipment FOREIGN KEY (warehouse_id) 
        REFERENCES warehouses(warehouse_id) ON DELETE CASCADE
);

-- Returns table
CREATE TABLE IF NOT EXISTS returns (
    return_id SERIAL PRIMARY KEY,
    shipment_id INTEGER,
    return_date DATE NOT NULL,
    reason TEXT,
    status VARCHAR(50) DEFAULT 'pending',
    refund_amount DECIMAL(10, 2),
    warehouse_id INTEGER,
    CONSTRAINT fk_shipment_return FOREIGN KEY (shipment_id) 
        REFERENCES shipments(shipment_id) ON DELETE SET NULL,
    CONSTRAINT fk_warehouse_return FOREIGN KEY (warehouse_id) 
        REFERENCES warehouses(warehouse_id) ON DELETE SET NULL
);
