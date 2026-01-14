import pandas as pd
from sqlalchemy import create_engine, text
from config import *


def create_database_engine():
    """
    Create SQLAlchemy database engine
    Works with both SQLite and PostgreSQL
    
    Returns:
        SQLAlchemy engine
    """
    print(f"Creating database connection...")
    print(f"  Type: {DB_TYPE}")
    print(f"  URL: {DATABASE_URL}")
    
    engine = create_engine(DATABASE_URL)
    
    # Test connection
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    
    print("✓ Database connection established")
    return engine


def create_tables(engine):
    """
    Create database tables using SQLAlchemy
    Compatible with both SQLite and PostgreSQL
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nCreating database tables...")
    
    with engine.connect() as conn:
        # Customers table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                first_name VARCHAR(100) NOT NULL,
                last_name VARCHAR(100) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE,
                city VARCHAR(100),
                signup_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Products table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                category VARCHAR(100),
                price DECIMAL(10, 2) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Orders table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id VARCHAR(50) PRIMARY KEY,
                order_date TIMESTAMP NOT NULL,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER NOT NULL,
                unit_price DECIMAL(10, 2) NOT NULL,
                subtotal DECIMAL(10, 2),
                tax DECIMAL(10, 2),
                shipping DECIMAL(10, 2),
                total DECIMAL(10, 2) NOT NULL,
                status VARCHAR(50),
                payment_method VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        conn.commit()
    
    print("✓ Tables created successfully")


def create_indexes(engine):
    """
    Create indexes for better query performance
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nCreating indexes...")
    
    with engine.connect() as conn:
        # Indexes on orders table
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_orders_date 
            ON orders(order_date)
        """))
        
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_orders_customer 
            ON orders(customer_id)
        """))
        
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_orders_product 
            ON orders(product_id)
        """))
        
        conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_orders_status 
            ON orders(status)
        """))
        
        conn.commit()
    
    print("✓ Indexes created successfully")


def load_csv_to_table(engine, csv_path, table_name, if_exists='replace'):
    """
    Load CSV file into database table using SQLAlchemy
    
    Args:
        engine: SQLAlchemy engine
        csv_path: Path to CSV file
        table_name: Name of database table
        if_exists: What to do if table exists
    """
    print(f"\nLoading {csv_path.name} into {table_name} table...")
    
    df = pd.read_csv(csv_path)
    print(f"  Read {len(df)} records from CSV")
    
    # Load to database using SQLAlchemy
    df.to_sql(table_name, engine, if_exists=if_exists, index=False)
    
    # Verify
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
        count = result.scalar()
    
    print(f"✓ Loaded {count} records into {table_name}")


def main():
    """Main function to run data storage"""
    print("="*70)
    print("STAGE 2: DATA STORAGE")
    print("="*70)
    
    # Create database engine
    engine = create_database_engine()
    
    try:
        # Create tables
        create_tables(engine)
        
        # Load data from CSV files
        load_csv_to_table(engine, RAW_DATA_DIR / 'customers.csv', TABLE_CUSTOMERS)
        load_csv_to_table(engine, RAW_DATA_DIR / 'products.csv', TABLE_PRODUCTS)
        load_csv_to_table(engine, RAW_DATA_DIR / 'orders.csv', TABLE_ORDERS)
        
        # Create indexes
        create_indexes(engine)
        
        # Summary
        print("\n" + "="*70)
        print("✓ DATA STORAGE COMPLETE")
        print("="*70)
        
        with engine.connect() as conn:
            customers_count = conn.execute(text('SELECT COUNT(*) FROM customers')).scalar()
            products_count = conn.execute(text('SELECT COUNT(*) FROM products')).scalar()
            orders_count = conn.execute(text('SELECT COUNT(*) FROM orders')).scalar()
        
        print(f"\nDatabase: {DB_TYPE}")
        print(f"  Customers: {customers_count:,} records")
        print(f"  Products:  {products_count:,} records")
        print(f"  Orders:    {orders_count:,} records")
        
    finally:
        engine.dispose()
        print("\n✓ Database connection closed")


if __name__ == "__main__":
    main()