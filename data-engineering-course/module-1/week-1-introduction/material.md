# Simple Data Engineering Pipeline: E-commerce Order Processing System

A beginner-friendly data engineering pipeline demonstrating the complete lifecycle:
Generation → Storage → Transformation → Serving

## Learning Objectives

- ✅ Understand ETL (Extract-Transform-Load) process
- ✅ Work with CSV and Parquet file formats
- ✅ Use SQLite for data storage
- ✅ Perform data aggregations and transformations
- ✅ Create analytics reports from raw data


## Architecture

```
[Generate]  →  [Store]  →  [Transform]  →  [Serve]
   CSV         Database      Analytics      Exports
                Data Lake     Tables         API/CSV
```


## 📁 Project Structure

```
simple-data-pipeline/
├── README.md                      # Main documentation
├── requirements.txt               # Python dependencies
├── config.py                      # Configuration settings
├── 01_generate_data.py           # Stage 1: Data Generation
├── 02_store_data.py              # Stage 2: Storage
├── 03_transform_data.py          # Stage 3: Transformation
├── 04_serve_data.py              # Stage 4: Data Serving
├── run_pipeline.py               # Main pipeline orchestrator
├── data/                          # Generated data files
│   ├── raw/                      # Raw CSV files
│   ├── processed/                # Processed data
│   └── exports/                  # Final exports
└── database/
    └── ecommerce.db              # SQLite database

```


## What This Pipeline Does

**Scenario**: Process e-commerce orders from generation to analytics

**Pipeline Stages**:
1. **Generate Data**: Create fake order data (CSV files)
2. **Store Data**: Load into database and data lake
3. **Transform Data**: Clean and aggregate for analytics
4. **Serve Data**: Export for dashboards and reports

## Learning Path

### Prerequisites:

1. Install Docker
2. Clone/Download the project

```
git clone simple-data-pipeline
cd simple-data-pipeline
```

3. Start the docker

```
docker-compose up
```

### 1. Install Dependencies

Make sure to activate your virtual environment. See [prerequisites](#prerequisites).

```bash
uv pip install -r requirements.txt
```

### 2. Run Individual Pipeline Stages

#### 2.1. Data Generation

**File**: `01_generate_data.py`

**What it does**:
- Generates fake customers (50 by default)
- Creates product catalog (20 products)
- Generates random orders (500 by default)
- Saves everything to CSV files

**Output**:
```
data/raw/
├── customers.csv    # Customer information
├── products.csv     # Product catalog
└── orders.csv       # Order transactions
```

Command:

```bash
# Generate data only
uv run python 01_generate_data.py

```

**Customization**:
Edit `config.py` to change:
- `NUM_ORDERS` - Number of orders to generate
- `NUM_CUSTOMERS` - Number of customers
- `ORDER_DATE_RANGE_DAYS` - Date range for orders


#### 2.2. Data Storage

**File**: `02_store_data.py`

**What it does**:
- Creates SQLite database
- Creates tables (customers, products, orders)
- Loads CSV data into tables
- Creates indexes for performance

**Output**:
```
database/
└── ecommerce.db    # SQLite database
```

**Tables created**:
- `customers` - Customer records
- `products` - Product catalog
- `orders` - Order transactions

Command:
```bash

# Store data only
uv run python 02_store_data.py


```

**View the database**:
```bash
# Using SQLite command line
sqlite3 database/ecommerce.db

# Inside SQLite:
.tables              # List all tables
.schema orders       # View table structure
SELECT COUNT(*) FROM orders;  # Count records
```



#### 2.3. Data Transformation

**File**: `03_transform_data.py`

**What it does**:
- Aggregates daily sales metrics
- Calculates product performance
- Creates customer segments (Bronze/Silver/Gold)
- Saves results to database AND Parquet files

**Output**:

Database tables:
- `daily_sales` - Daily aggregated metrics
- `product_performance` - Product analytics
- `customer_summary` - Customer lifetime value

Parquet files:
```
data/processed/
├── daily_sales.parquet
├── product_performance.parquet
└── customer_summary.parquet
```

Command:

```bash
# Transform data only
python 03_transform_data.py

```

**Example Query**:
```sql
-- Top 5 selling products
SELECT product_name, total_revenue 
FROM product_performance 
ORDER BY total_revenue DESC 
LIMIT 5;
```


#### 2.4. Data Serving

**File**: `04_serve_data.py`

**What it does**:
- Exports analytics to CSV (for BI tools like Excel, Tableau)
- Creates JSON files (for APIs, web apps)
- Generates executive summary report

**Output**:
```
data/exports/
├── daily_sales_report.csv          # Daily sales data
├── product_performance_report.csv  # Product analytics
├── customer_segments_report.csv    # Customer data
├── executive_summary.json          # Key metrics
├── api_top_products.json          # Top 10 products
└── api_recent_orders.json         # Recent 50 orders
```

Command:

```bash
# Serve data only
python 04_serve_data.py
```

**Use the outputs**:
- Open CSV files in Excel for analysis
- Use JSON files in web applications
- Import to BI tools (Tableau, Power BI)



### 3. Run All Stages at Once

Main Pipeline Orchestrator
Runs all stages of the data pipeline in sequence

This script executes:
1. Data Generation
2. Data Storage
3. Data Transformation
4. Data Serving

Run: python run_pipeline.py


### Output Files

After running the pipeline, you'll find:

- `data/raw/orders.csv` - Generated order data
- `data/raw/customers.csv` - Customer data
- `data/raw/products.csv` - Product catalog
- `database/ecommerce.db` - SQLite database
- `data/processed/*.parquet` - Processed analytics data
- `data/exports/*.csv` - Final analytics reports


## Next Steps

1. Modify data generation parameters in `config.py`
2. Add your own transformations in `03_transform_data.py`
3. Create custom reports in `04_serve_data.py`
4. Explore the SQLite database with any SQL client

## Troubleshooting

**Problem**: Module not found
```bash
pip install -r requirements.txt
```

**Problem**: Permission denied
```bash
chmod +x run_pipeline.py
```

**Problem**: Data files not found
```bash
# Make sure to run from project root
cd simple-data-pipeline
python run_pipeline.py
```

