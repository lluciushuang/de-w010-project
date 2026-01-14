
"""
Configuration file for the data pipeline
Now supports both SQLite and PostgreSQL
"""

from pathlib import Path
import os

# ============================================================
# DIRECTORY PATHS
# ============================================================

BASE_DIR = Path(__file__).parent

# Data directories
DATA_DIR = BASE_DIR / 'data'
RAW_DATA_DIR = DATA_DIR / 'raw'
PROCESSED_DATA_DIR = DATA_DIR / 'processed'
EXPORTS_DIR = DATA_DIR / 'exports'

# Database directory (for SQLite)
DATABASE_DIR = BASE_DIR / 'database'

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, EXPORTS_DIR, DATABASE_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

# Get database type from environment (default to SQLite)
DB_TYPE = os.getenv('DB_TYPE', 'sqlite')

if DB_TYPE == 'postgresql':
    # PostgreSQL configuration (for Docker)
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_USER = os.getenv('DB_USER', 'dataeng')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'dataeng123')
    DB_NAME = os.getenv('DB_NAME', 'ecommerce')
    
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    DATABASE_PATH = None  # Not used for PostgreSQL
    
else:
    # SQLite configuration (for local development)
    DATABASE_PATH = DATABASE_DIR / 'ecommerce.db'
    DATABASE_URL = f"sqlite:///{DATABASE_PATH}"


# ============================================================
# DATA GENERATION SETTINGS
# ============================================================

# Get from environment or use defaults
NUM_ORDERS = int(os.getenv('NUM_ORDERS', '500'))
NUM_CUSTOMERS = int(os.getenv('NUM_CUSTOMERS', '50'))
NUM_PRODUCTS = 20
ORDER_DATE_RANGE_DAYS = int(os.getenv('ORDER_DATE_RANGE_DAYS', '90'))
RANDOM_SEED = 42


# ============================================================
# PRODUCT CATALOG
# ============================================================

PRODUCTS = [
    {"id": 1, "name": "Laptop Pro 15", "category": "Electronics", "price": 1299.99},
    {"id": 2, "name": "Smartphone X", "category": "Electronics", "price": 899.99},
    {"id": 3, "name": "Wireless Headphones", "category": "Electronics", "price": 249.99},
    {"id": 4, "name": "Office Desk", "category": "Furniture", "price": 449.99},
    {"id": 5, "name": "Ergonomic Chair", "category": "Furniture", "price": 399.99},
    {"id": 6, "name": "4K Monitor", "category": "Electronics", "price": 549.99},
    {"id": 7, "name": "Mechanical Keyboard", "category": "Electronics", "price": 149.99},
    {"id": 8, "name": "Wireless Mouse", "category": "Electronics", "price": 79.99},
    {"id": 9, "name": "Desk Lamp", "category": "Furniture", "price": 89.99},
    {"id": 10, "name": "Bookshelf", "category": "Furniture", "price": 299.99},
    {"id": 11, "name": "USB-C Cable", "category": "Accessories", "price": 19.99},
    {"id": 12, "name": "Phone Case", "category": "Accessories", "price": 29.99},
    {"id": 13, "name": "Screen Protector", "category": "Accessories", "price": 14.99},
    {"id": 14, "name": "Laptop Bag", "category": "Accessories", "price": 59.99},
    {"id": 15, "name": "Power Bank", "category": "Electronics", "price": 49.99},
    {"id": 16, "name": "Webcam HD", "category": "Electronics", "price": 129.99},
    {"id": 17, "name": "Microphone", "category": "Electronics", "price": 99.99},
    {"id": 18, "name": "Standing Desk", "category": "Furniture", "price": 699.99},
    {"id": 19, "name": "Monitor Stand", "category": "Furniture", "price": 79.99},
    {"id": 20, "name": "Cable Organizer", "category": "Accessories", "price": 24.99},
]


# ============================================================
# CUSTOMER DATA
# ============================================================

CUSTOMER_CITIES = [
    "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
    "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose",
    "Austin", "Jacksonville", "Fort Worth", "Columbus", "Charlotte",
    "San Francisco", "Indianapolis", "Seattle", "Denver", "Boston"
]

FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Barbara", "David", "Elizabeth", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker",
]


# ============================================================
# BUSINESS RULES
# ============================================================

TAX_RATE = 0.08
FREE_SHIPPING_THRESHOLD = 100.00
STANDARD_SHIPPING_COST = 10.00

ORDER_STATUS_WEIGHTS = {
    'completed': 0.85,
    'pending': 0.10,
    'cancelled': 0.05
}

PAYMENT_METHODS = ['credit_card', 'debit_card', 'paypal', 'apple_pay']


# ============================================================
# FILE FORMATS
# ============================================================

CSV_ENCODING = 'utf-8'
CSV_INDEX = False
PARQUET_COMPRESSION = 'snappy'


# ============================================================
# TABLE NAMES
# ============================================================

TABLE_ORDERS = 'orders'
TABLE_CUSTOMERS = 'customers'
TABLE_PRODUCTS = 'products'
TABLE_DAILY_SALES = 'daily_sales'
TABLE_PRODUCT_PERFORMANCE = 'product_performance'
TABLE_CUSTOMER_SUMMARY = 'customer_summary'


# ============================================================
# LOGGING
# ============================================================

LOG_LEVEL = 'INFO'

# Print configuration on import
print(f"Configuration loaded:")
print(f"  Database: {DB_TYPE}")
print(f"  Connection: {DATABASE_URL}")
print(f"  Orders to generate: {NUM_ORDERS}")
