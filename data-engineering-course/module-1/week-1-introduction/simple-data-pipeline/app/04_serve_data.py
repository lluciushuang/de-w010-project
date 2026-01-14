"""
Stage 4: Data Serving
Exports analytics data for consumption by dashboards, reports, and APIs

This script creates:
- CSV exports for BI tools
- Summary reports
- API-ready JSON files

Now supports both SQLite and PostgreSQL via SQLAlchemy

Run: python 04_serve_data.py
"""

import pandas as pd
from sqlalchemy import create_engine, text
import json
from config import *


def create_engine_connection():
    """
    Create SQLAlchemy database engine
    Works with both SQLite and PostgreSQL
    
    Returns:
        SQLAlchemy engine
    """
    print(f"Connecting to database ({DB_TYPE})...")
    engine = create_engine(DATABASE_URL)
    
    # Test connection
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    
    print("✓ Connected to database")
    return engine


def export_daily_sales(engine):
    """
    Export daily sales data to CSV
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nExporting daily sales data...")
    
    df = pd.read_sql(f"SELECT * FROM {TABLE_DAILY_SALES} ORDER BY date", engine)
    
    filepath = EXPORTS_DIR / 'daily_sales_report.csv'
    df.to_csv(filepath, index=False)
    
    print(f"✓ Exported daily sales to {filepath}")
    print(f"  {len(df)} days of data")
    
    return df


def export_product_performance(engine):
    """
    Export product performance data to CSV
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nExporting product performance data...")
    
    df = pd.read_sql(
        f"SELECT * FROM {TABLE_PRODUCT_PERFORMANCE} ORDER BY total_revenue DESC",
        engine
    )
    
    filepath = EXPORTS_DIR / 'product_performance_report.csv'
    df.to_csv(filepath, index=False)
    
    print(f"✓ Exported product performance to {filepath}")
    print(f"  {len(df)} products")
    
    return df


def export_customer_segments(engine):
    """
    Export customer segmentation data to CSV
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nExporting customer segments data...")
    
    df = pd.read_sql(
        f"SELECT * FROM {TABLE_CUSTOMER_SUMMARY} ORDER BY total_spent DESC",
        engine
    )
    
    filepath = EXPORTS_DIR / 'customer_segments_report.csv'
    df.to_csv(filepath, index=False)
    
    print(f"✓ Exported customer segments to {filepath}")
    print(f"  {len(df)} customers")
    
    return df


def create_summary_report(engine):
    """
    Create executive summary report with key metrics
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nCreating summary report...")
    
    metrics = {}
    
    with engine.connect() as conn:
        # Total metrics
        result = conn.execute(text(
            "SELECT COUNT(*) FROM orders WHERE status = 'completed'"
        ))
        metrics['total_orders'] = result.scalar()
        
        result = conn.execute(text(
            "SELECT SUM(total) FROM orders WHERE status = 'completed'"
        ))
        metrics['total_revenue'] = result.scalar() or 0
        
        result = conn.execute(text(
            "SELECT COUNT(DISTINCT customer_id) FROM orders"
        ))
        metrics['total_customers'] = result.scalar()
        
        # Average metrics
        result = conn.execute(text(
            "SELECT AVG(total) FROM orders WHERE status = 'completed'"
        ))
        metrics['avg_order_value'] = result.scalar() or 0
        
        # Top product
        result = conn.execute(text(f"""
            SELECT product_name, total_revenue 
            FROM {TABLE_PRODUCT_PERFORMANCE}
            ORDER BY total_revenue DESC 
            LIMIT 1
        """))
        top_product = result.fetchone()
        
        if top_product:
            metrics['top_product'] = top_product[0]
            metrics['top_product_revenue'] = float(top_product[1])
        else:
            metrics['top_product'] = 'N/A'
            metrics['top_product_revenue'] = 0
        
        # Top customer
        result = conn.execute(text(f"""
            SELECT customer_name, total_spent 
            FROM {TABLE_CUSTOMER_SUMMARY}
            ORDER BY total_spent DESC 
            LIMIT 1
        """))
        top_customer = result.fetchone()
        
        if top_customer:
            metrics['top_customer'] = top_customer[0]
            metrics['top_customer_spent'] = float(top_customer[1])
        else:
            metrics['top_customer'] = 'N/A'
            metrics['top_customer_spent'] = 0
    
    # Customer segments
    segments = pd.read_sql(
        f"SELECT customer_segment, COUNT(*) as count FROM {TABLE_CUSTOMER_SUMMARY} GROUP BY customer_segment",
        engine
    )
    metrics['customer_segments'] = segments.to_dict('records')
    
    # Round numeric values
    metrics['total_revenue'] = round(float(metrics['total_revenue']), 2)
    metrics['avg_order_value'] = round(float(metrics['avg_order_value']), 2)
    metrics['top_product_revenue'] = round(float(metrics['top_product_revenue']), 2)
    metrics['top_customer_spent'] = round(float(metrics['top_customer_spent']), 2)
    
    # Save as JSON
    json_path = EXPORTS_DIR / 'executive_summary.json'
    with open(json_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"✓ Created executive summary: {json_path}")
    
    # Print summary
    print("\n" + "="*70)
    print("EXECUTIVE SUMMARY")
    print("="*70)
    print(f"\nOverall Performance:")
    print(f"  Total Orders:      {metrics['total_orders']:,}")
    print(f"  Total Revenue:     ${metrics['total_revenue']:,.2f}")
    print(f"  Total Customers:   {metrics['total_customers']:,}")
    print(f"  Avg Order Value:   ${metrics['avg_order_value']:.2f}")
    
    print(f"\nTop Performers:")
    print(f"  Best Product:      {metrics['top_product']} (${metrics['top_product_revenue']:,.2f})")
    print(f"  Best Customer:     {metrics['top_customer']} (${metrics['top_customer_spent']:,.2f})")
    
    print(f"\nCustomer Segments:")
    for segment in metrics['customer_segments']:
        segment_name = segment.get('customer_segment', 'Unknown')
        segment_count = segment.get('count', 0)
        print(f"  {segment_name:8} : {segment_count:3} customers")
    
    return metrics


def create_api_endpoints(engine):
    """
    Create JSON files simulating API endpoints
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nCreating API endpoint files...")
    
    # Top 10 products
    top_products = pd.read_sql(f"""
        SELECT product_name, category, total_revenue, total_quantity_sold
        FROM {TABLE_PRODUCT_PERFORMANCE}
        ORDER BY total_revenue DESC
        LIMIT 10
    """, engine)
    
    # Convert Decimal to float for JSON serialization
    for col in ['total_revenue']:
        if col in top_products.columns:
            top_products[col] = top_products[col].astype(float)
    
    api_path = EXPORTS_DIR / 'api_top_products.json'
    top_products.to_json(api_path, orient='records', indent=2)
    print(f"✓ Created API endpoint: {api_path}")
    
    # Recent orders
    recent_orders = pd.read_sql("""
        SELECT order_id, order_date, customer_id, total, status
        FROM orders
        ORDER BY order_date DESC
        LIMIT 50
    """, engine)
    
    # Convert Decimal to float for JSON serialization
    for col in ['total']:
        if col in recent_orders.columns:
            recent_orders[col] = recent_orders[col].astype(float)
    
    api_path = EXPORTS_DIR / 'api_recent_orders.json'
    recent_orders.to_json(api_path, orient='records', indent=2, date_format='iso')
    print(f"✓ Created API endpoint: {api_path}")


def export_category_analysis(engine):
    """
    Export category-level analysis
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nExporting category analysis...")
    
    query = f"""
        SELECT 
            category,
            COUNT(DISTINCT product_id) as product_count,
            SUM(total_quantity_sold) as total_units_sold,
            SUM(total_revenue) as category_revenue,
            AVG(total_revenue) as avg_product_revenue
        FROM {TABLE_PRODUCT_PERFORMANCE}
        GROUP BY category
        ORDER BY category_revenue DESC
    """
    
    df = pd.read_sql(query, engine)
    
    # Convert Decimal to float
    for col in ['category_revenue', 'avg_product_revenue']:
        if col in df.columns:
            df[col] = df[col].astype(float).round(2)
    
    filepath = EXPORTS_DIR / 'category_analysis.csv'
    df.to_csv(filepath, index=False)
    
    print(f"✓ Exported category analysis to {filepath}")
    print(f"  {len(df)} categories analyzed")
    
    return df


def export_time_series_data(engine):
    """
    Export time series data for visualization
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nExporting time series data...")
    
    query = f"""
        SELECT 
            date,
            total_orders,
            total_revenue,
            avg_order_value,
            unique_customers,
            completed_orders
        FROM {TABLE_DAILY_SALES}
        ORDER BY date
    """
    
    df = pd.read_sql(query, engine)
    
    # Convert Decimal to float
    numeric_cols = ['total_revenue', 'avg_order_value']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df[col].astype(float).round(2)
    
    # Save as CSV for easy import to visualization tools
    csv_path = EXPORTS_DIR / 'time_series_data.csv'
    df.to_csv(csv_path, index=False)
    print(f"✓ Exported time series data to {csv_path}")
    
    # Also save as JSON for web applications
    json_path = EXPORTS_DIR / 'time_series_data.json'
    df.to_json(json_path, orient='records', date_format='iso', indent=2)
    print(f"✓ Exported time series JSON to {json_path}")
    
    return df


def create_data_quality_report(engine):
    """
    Create data quality report
    
    Args:
        engine: SQLAlchemy engine
    """
    print("\nCreating data quality report...")
    
    quality_metrics = {}
    
    with engine.connect() as conn:
        # Total records
        result = conn.execute(text("SELECT COUNT(*) FROM orders"))
        quality_metrics['total_records'] = result.scalar()
        
        # Completed vs pending vs cancelled
        result = conn.execute(text("""
            SELECT status, COUNT(*) as count 
            FROM orders 
            GROUP BY status
        """))
        status_counts = {row[0]: row[1] for row in result}
        quality_metrics['status_distribution'] = status_counts
        
        # Data completeness
        result = conn.execute(text("""
            SELECT 
                COUNT(*) as total,
                COUNT(customer_id) as has_customer,
                COUNT(product_id) as has_product,
                COUNT(total) as has_total
            FROM orders
        """))
        completeness = result.fetchone()
        quality_metrics['data_completeness'] = {
            'total_records': completeness[0],
            'customer_id_filled': completeness[1],
            'product_id_filled': completeness[2],
            'total_filled': completeness[3],
            'completeness_rate': round((completeness[1] / completeness[0]) * 100, 2) if completeness[0] > 0 else 0
        }
        
        # Date range
        result = conn.execute(text("""
            SELECT MIN(order_date), MAX(order_date)
            FROM orders
        """))
        date_range = result.fetchone()
        quality_metrics['date_range'] = {
            'earliest': str(date_range[0]) if date_range[0] else None,
            'latest': str(date_range[1]) if date_range[1] else None
        }
    
    # Save report
    json_path = EXPORTS_DIR / 'data_quality_report.json'
    with open(json_path, 'w') as f:
        json.dump(quality_metrics, f, indent=2)
    
    print(f"✓ Created data quality report: {json_path}")
    print(f"\n  Data Quality Metrics:")
    print(f"    Total Records: {quality_metrics['total_records']:,}")
    print(f"    Completeness: {quality_metrics['data_completeness']['completeness_rate']}%")
    print(f"    Status Distribution: {quality_metrics['status_distribution']}")
    
    return quality_metrics


def main():
    """Main function to run data serving"""
    print("="*70)
    print("STAGE 4: DATA SERVING")
    print("="*70)
    
    # Create database engine
    engine = create_engine_connection()
    
    try:
        # Export analytics data
        daily_sales_df = export_daily_sales(engine)
        product_perf_df = export_product_performance(engine)
        customer_seg_df = export_customer_segments(engine)
        
        # Create summary report
        summary_metrics = create_summary_report(engine)
        
        # Create API endpoints
        create_api_endpoints(engine)
        
        # Additional exports
        category_df = export_category_analysis(engine)
        timeseries_df = export_time_series_data(engine)
        
        # Data quality report
        quality_report = create_data_quality_report(engine)
        
        print("\n" + "="*70)
        print("✓ DATA SERVING COMPLETE")
        print("="*70)
        print(f"\nExports saved to: {EXPORTS_DIR}")
        
        print("\nCSV Reports:")
        print("  - daily_sales_report.csv")
        print("  - product_performance_report.csv")
        print("  - customer_segments_report.csv")
        print("  - category_analysis.csv")
        print("  - time_series_data.csv")
        
        print("\nJSON Files:")
        print("  - executive_summary.json")
        print("  - api_top_products.json")
        print("  - api_recent_orders.json")
        print("  - time_series_data.json")
        print("  - data_quality_report.json")
        
        print(f"\nTotal files created: 10")
        print(f"Dashboard-ready: ✓")
        print(f"API-ready: ✓")
        print(f"BI-tool ready: ✓")
        
    except Exception as e:
        print(f"\n✗ Error during data serving: {e}")
        import traceback
        traceback.print_exc()
        raise
        
    finally:
        engine.dispose()
        print("\n✓ Database connection closed")


if __name__ == "__main__":
    main()