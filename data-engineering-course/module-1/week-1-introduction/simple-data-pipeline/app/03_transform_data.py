"""
Stage 3: Data Transformation
Now works with both SQLite and PostgreSQL
"""

import pandas as pd
from sqlalchemy import create_engine, text
from config import *


def create_engine_connection():
    """Create SQLAlchemy engine"""
    print(f"Connecting to database ({DB_TYPE})...")
    engine = create_engine(DATABASE_URL)
    print("✓ Connected to database")
    return engine

def ensure_schema(engine, schema_name="analytics"):
    """Create schema if it doesn't exist (PostgreSQL only)."""
    with engine.begin() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))

def transform_daily_sales(engine):
    """Create daily sales aggregation"""
    print("\nTransforming daily sales data...")
    
    # Use CAST for PostgreSQL compatibility
    query = """
        SELECT 
            CAST(order_date AS DATE) as date,
            COUNT(*) as total_orders,
            COUNT(DISTINCT customer_id) as unique_customers,
            SUM(CASE WHEN status = 'completed' THEN total ELSE 0 END) as total_revenue,
            AVG(CASE WHEN status = 'completed' THEN total ELSE NULL END) as avg_order_value,
            SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed_orders,
            SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) as pending_orders,
            SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) as cancelled_orders
        FROM orders
        GROUP BY CAST(order_date AS DATE)
        ORDER BY date
    """
    
    df = pd.read_sql(query, engine)
    df['total_revenue'] = df['total_revenue'].round(2)
    df['avg_order_value'] = df['avg_order_value'].round(2)
    
    df.to_sql(TABLE_DAILY_SALES, engine, if_exists='replace', index=False)
    
    print(f"✓ Created daily_sales table with {len(df)} days of data")
    return df


def transform_product_performance(engine):
    """Create product performance analytics"""
    print("\nTransforming product performance data...")
    
    query = """
        SELECT 
            p.id as product_id,
            p.name as product_name,
            p.category,
            p.price as list_price,
            COUNT(o.order_id) as total_orders,
            SUM(o.quantity) as total_quantity_sold,
            SUM(CASE WHEN o.status = 'completed' THEN o.total ELSE 0 END) as total_revenue,
            AVG(CASE WHEN o.status = 'completed' THEN o.unit_price ELSE NULL END) as avg_selling_price,
            SUM(CASE WHEN o.status = 'completed' THEN 1 ELSE 0 END) as completed_orders
        FROM products p
        LEFT JOIN orders o ON p.id = o.product_id
        GROUP BY p.id, p.name, p.category, p.price
        ORDER BY total_revenue DESC
    """
    
    df = pd.read_sql(query, engine)
    df['revenue_per_unit'] = (df['total_revenue'] / df['total_quantity_sold']).round(2)
    df['total_revenue'] = df['total_revenue'].round(2)
    df['avg_selling_price'] = df['avg_selling_price'].round(2)
    
    df.to_sql(TABLE_PRODUCT_PERFORMANCE, engine, if_exists='replace', index=False)
    
    print(f"✓ Created product_performance table with {len(df)} products")
    return df


def transform_customer_summary(engine):
    """Create customer summary analytics"""
    print("\nTransforming customer summary data...")
    
    # Use || for string concatenation (PostgreSQL compatible)
    query = """
        SELECT 
            c.customer_id,
            c.first_name || ' ' || c.last_name as customer_name,
            c.email,
            c.city,
            c.signup_date,
            COUNT(o.order_id) as total_orders,
            SUM(CASE WHEN o.status = 'completed' THEN o.total ELSE 0 END) as total_spent,
            AVG(CASE WHEN o.status = 'completed' THEN o.total ELSE NULL END) as avg_order_value,
            MIN(o.order_date) as first_order_date,
            MAX(o.order_date) as last_order_date,
            COUNT(DISTINCT o.product_id) as unique_products_purchased,
            SUM(CASE WHEN o.status = 'completed' THEN 1 ELSE 0 END) as completed_orders
        FROM customers c
        LEFT JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_id, c.first_name, c.last_name, c.email, c.city, c.signup_date
        ORDER BY total_spent DESC
    """
    
    df = pd.read_sql(query, engine)
    
    df['last_order_date'] = pd.to_datetime(df['last_order_date'])
    df['days_since_last_order'] = (pd.Timestamp.now() - df['last_order_date']).dt.days
    
    df['customer_segment'] = pd.cut(
        df['total_spent'],
        bins=[0, 500, 2000, float('inf')],
        labels=['Bronze', 'Silver', 'Gold']
    )
    
    df['total_spent'] = df['total_spent'].round(2)
    df['avg_order_value'] = df['avg_order_value'].round(2)
    
    df.to_sql(TABLE_CUSTOMER_SUMMARY, engine, if_exists='replace', index=False)
    
    print(f"✓ Created customer_summary table with {len(df)} customers")
    print(f"\n  Customer segments:")
    print(df['customer_segment'].value_counts().to_string())
    
    return df

def save_to_postgresql(df, engine, table_name, schema_name="analytics"):
    """
    Save DataFrame to PostgreSQL in a dedicated schema (e.g., analytics.table_name)
    """
    print(f"  Saving to PostgreSQL table: {schema_name}.{table_name}")

    df.to_sql(
        name=table_name,
        con=engine,
        schema=schema_name,     # <-- key change
        if_exists="replace",
        index=False,
        method="multi"
    )

    print(f"  ✓ Saved {len(df)} rows to {schema_name}.{table_name}")


def main():
    print("=" * 70)
    print("STAGE 3: DATA TRANSFORMATION")
    print("=" * 70)

    engine = create_engine_connection()

    try:
        # Ensure schema exists
        ensure_schema(engine, "analytics")

        daily_sales_df = transform_daily_sales(engine)
        product_perf_df = transform_product_performance(engine)
        customer_summary_df = transform_customer_summary(engine)

        print("\nSaving transformed data to PostgreSQL analytics schema...")
        save_to_postgresql(daily_sales_df, engine, "daily_sales", schema_name="analytics")
        save_to_postgresql(product_perf_df, engine, "product_performance", schema_name="analytics")
        save_to_postgresql(customer_summary_df, engine, "customer_summary", schema_name="analytics")

        print("\n" + "=" * 70)
        print("✓ DATA TRANSFORMATION COMPLETE")
        print("=" * 70)

    finally:
        engine.dispose()
        print("\n✓ Database connection closed")


if __name__ == "__main__":
    main()