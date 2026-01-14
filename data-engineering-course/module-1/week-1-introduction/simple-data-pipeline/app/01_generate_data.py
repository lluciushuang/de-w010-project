"""
Stage 1: Data Generation
Generates fake e-commerce data (orders, customers, products)

This script creates:
- customers.csv: Customer information
- products.csv: Product catalog  
- orders.csv: Order transactions

Run: python 01_generate_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from config import *

# Set random seed for reproducibility
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)


def generate_customers(num_customers: int = NUM_CUSTOMERS) -> pd.DataFrame:
    """
    Generate fake customer data
    
    Args:
        num_customers: Number of customers to generate
        
    Returns:
        DataFrame with customer information
    """
    print(f"Generating {num_customers} customers...")
    
    customers = []
    
    for i in range(1, num_customers + 1):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        
        customer = {
            'customer_id': i,
            'first_name': first_name,
            'last_name': last_name,
            'email': f"{first_name.lower()}.{last_name.lower()}@email.com",
            'city': random.choice(CUSTOMER_CITIES),
            'signup_date': (datetime.now() - timedelta(days=random.randint(30, 730))).date(),
        }
        customers.append(customer)
    
    df = pd.DataFrame(customers)
    print(f"✓ Generated {len(df)} customers")
    
    return df


def generate_products() -> pd.DataFrame:
    """
    Generate product catalog from config
    
    Returns:
        DataFrame with product information
    """
    print(f"Generating product catalog...")
    
    df = pd.DataFrame(PRODUCTS)
    print(f"✓ Generated {len(df)} products")
    
    return df


def generate_orders(
    customers_df: pd.DataFrame, 
    products_df: pd.DataFrame,
    num_orders: int = NUM_ORDERS
) -> pd.DataFrame:
    """
    Generate fake order data
    
    Args:
        customers_df: DataFrame with customer data
        products_df: DataFrame with product data
        num_orders: Number of orders to generate
        
    Returns:
        DataFrame with order information
    """
    print(f"Generating {num_orders} orders...")
    
    orders = []
    start_date = datetime.now() - timedelta(days=ORDER_DATE_RANGE_DAYS)
    
    for i in range(1, num_orders + 1):
        # Random customer and product
        customer = customers_df.sample(1).iloc[0]
        product = products_df.sample(1).iloc[0]
        
        # Order details
        quantity = random.randint(1, 5)
        order_date = start_date + timedelta(
            days=random.randint(0, ORDER_DATE_RANGE_DAYS),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
        
        # Calculate amounts
        subtotal = product['price'] * quantity
        tax = subtotal * TAX_RATE
        
        # Apply shipping cost
        if subtotal >= FREE_SHIPPING_THRESHOLD:
            shipping = 0.0
        else:
            shipping = STANDARD_SHIPPING_COST
        
        total = subtotal + tax + shipping
        
        # Random status based on weights
        status = random.choices(
            list(ORDER_STATUS_WEIGHTS.keys()),
            weights=list(ORDER_STATUS_WEIGHTS.values())
        )[0]
        
        order = {
            'order_id': f'ORD{i:06d}',
            'order_date': order_date,
            'customer_id': customer['customer_id'],
            'product_id': product['id'],
            'quantity': quantity,
            'unit_price': product['price'],
            'subtotal': round(subtotal, 2),
            'tax': round(tax, 2),
            'shipping': round(shipping, 2),
            'total': round(total, 2),
            'status': status,
            'payment_method': random.choice(PAYMENT_METHODS),
        }
        orders.append(order)
    
    df = pd.DataFrame(orders)
    
    # Sort by date
    df = df.sort_values('order_date').reset_index(drop=True)
    
    print(f"✓ Generated {len(df)} orders")
    print(f"  Date range: {df['order_date'].min()} to {df['order_date'].max()}")
    print(f"  Total value: ${df[df['status']=='completed']['total'].sum():,.2f}")
    
    return df


def save_data(customers_df: pd.DataFrame, products_df: pd.DataFrame, orders_df: pd.DataFrame):
    """
    Save generated data to CSV files
    
    Args:
        customers_df: Customer DataFrame
        products_df: Product DataFrame
        orders_df: Order DataFrame
    """
    print("\nSaving data to CSV files...")
    
    # Save customers
    customers_path = RAW_DATA_DIR / 'customers.csv'
    customers_df.to_csv(customers_path, index=CSV_INDEX, encoding=CSV_ENCODING)
    print(f"✓ Saved customers to {customers_path}")
    
    # Save products
    products_path = RAW_DATA_DIR / 'products.csv'
    products_df.to_csv(products_path, index=CSV_INDEX, encoding=CSV_ENCODING)
    print(f"✓ Saved products to {products_path}")
    
    # Save orders
    orders_path = RAW_DATA_DIR / 'orders.csv'
    orders_df.to_csv(orders_path, index=CSV_INDEX, encoding=CSV_ENCODING)
    print(f"✓ Saved orders to {orders_path}")


def main():
    """Main function to run data generation"""
    print("="*70)
    print("STAGE 1: DATA GENERATION")
    print("="*70)
    
    # Generate data
    customers_df = generate_customers()
    products_df = generate_products()
    orders_df = generate_orders(customers_df, products_df)
    
    # Save to files
    save_data(customers_df, products_df, orders_df)
    
    print("\n" + "="*70)
    print("✓ DATA GENERATION COMPLETE")
    print("="*70)
    print(f"\nGenerated files in: {RAW_DATA_DIR}")
    print("  - customers.csv")
    print("  - products.csv")
    print("  - orders.csv")


if __name__ == "__main__":
    main()