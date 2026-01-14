# Simple Data Engineering Pipeline
## Complete User Guide & Documentation

---

## 📖 Table of Contents

1. [Overview](#overview)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Pipeline Stages](#pipeline-stages)
5. [Configuration](#configuration)
6. [File Descriptions](#file-descriptions)
7. [Output Files](#output-files)
8. [Troubleshooting](#troubleshooting)
9. [Customization](#customization)
10. [Learning Path](#learning-path)

---

## Overview

### What is This?

A **simple, educational data engineering pipeline** that processes e-commerce orders through the complete data lifecycle:

```
Generate → Store → Transform → Serve
```

### Why Use This?

- ✅ **Learn data engineering concepts** hands-on
- ✅ **Understand the full data lifecycle** from generation to serving
- ✅ **Practice with realistic data** (e-commerce orders)
- ✅ **See modular pipeline design** (one stage per file)
- ✅ **No complex setup** (just Python + SQLite)

### Key Features

- **4 clear stages**: Each in its own Python file
- **Real-world scenario**: E-commerce order processing
- **Multiple outputs**: Database, CSV, Parquet, JSON
- **Full documentation**: Comments in every file
- **Customizable**: Easy to modify via config.py

---

## Installation

### Step 1: Clone the Code Repository

Clone th repository from: TBD

```bash
git clone git@github.com:oktavianidewi/uc_de_material.git
cd data-engineering-course/module-1/week-1-introduction
```

### Step 2: Install Docker

Docker packages your application and all its dependencies into containers, ensuring it runs the same everywhere.

**Windows/Mac**: 
- Download [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Install and start Docker Desktop

**Linux**:
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Install Docker Compose
sudo apt-get install docker-compose
```

**Verify Installation**:
```bash
docker --version
docker-compose --version
```

### Step 3: Run Application and Postgres Database on Docker
```bash
# Start database only
docker compose -f container/docker-compose.yml up -d postgres

# Wait for database to be ready
docker compose -f container/docker-compose.yml ps

```



## Data Pipeline Stages

### Stage 1: Data Generation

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

**Run standalone**:
```bash
docker compose -f container/docker-compose.yml run pipeline python 01_generate_data.py
```

**Output**:
![](../assets/01_generate_data.png)


**Customization**:
Edit `config.py` to change:
- `NUM_ORDERS` - Number of orders to generate
- `NUM_CUSTOMERS` - Number of customers
- `ORDER_DATE_RANGE_DAYS` - Date range for orders


### Stage 2: Data Storage

**File**: `02_store_data.py`

**What it does**: TBD
- Creates SQLite database
- Creates tables (customers, products, orders)
- Loads CSV data into tables
- Creates indexes for performance

**Output**:
![](../assets/02_store_data.png)


**Tables created**:
- `customers` - Customer records
- `products` - Product catalog
- `orders` - Order transactions

**Run standalone**:
```bash
docker compose -f container/docker-compose.yml run pipeline python 02_store_data.py
```

**View the database**:
TBD


![](../assets/pg-psql-connect.png)


#### Option 1: Using pgAdmin (Web UI)
```bash
# Start pgAdmin
docker compose -f container/docker-compose.yml --profile tools up -d pgadmin
```

![](../assets/02_store_data_view_pgadmin.png)


```
# Open browser to http://localhost:5050
# Login: admin@dataeng.com / admin123

# Add server connection:
# Host: host.docker.internal
# Port: 5432
# Database: ecommerce
# Username: dataeng
# Password: dataeng123
```



#### Option 2: From Your Host Machine
```bash
# Install PostgreSQL client on your machine
# Then connect to localhost:5432

psql -h localhost -p 5432 -U dataeng -d ecommerce
```

![](../assets/pg-psql-connect.png)




### Stage 3: Data Transformation

**File**: `03_transform_data.py`

**What it does**:
- Aggregates daily sales metrics
- Calculates product performance
- Creates customer segments (Bronze/Silver/Gold)
- Saves results to database AND Parquet files


**Run standalone**:
```bash
docker compose -f container/docker-compose.yml run pipeline python 03_transform_data.py
```

**Output**:

![](../assets/03_transform_data.png)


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

**Example Query**:
```sql
-- Top 5 selling products
SELECT product_name, total_revenue 
FROM product_performance 
ORDER BY total_revenue DESC 
LIMIT 5;
```


### Stage 4: Data Serving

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

**Run standalone**:
```bash
docker compose -f container/docker-compose.yml run pipeline python 04_serve_data.py
```

**Use the outputs**:
- Open CSV files in Excel for analysis
- Use JSON files in web applications
- Import to BI tools (Tableau, Power BI)

---

## Configuration


### Environment Variables

Create `.env` file to customize:
```bash
# Database
DB_TYPE=postgresql
DB_HOST=postgres
DB_PORT=5432
DB_USER=dataeng
DB_PASSWORD=dataeng123
DB_NAME=ecommerce

# Data Generation
NUM_ORDERS=1000
NUM_CUSTOMERS=100
ORDER_DATE_RANGE_DAYS=180
```

Then run:
```bash
docker-compose --env-file .env up
```

### Modify docker-compose.yml
```yaml
# Change number of orders
services:
  pipeline:
    environment:
      NUM_ORDERS: 1000  # Change this
```



### Edit `config.py` to Customize

#### Change Data Volume

```python
# Generate more or less data
NUM_ORDERS = 1000      # Default: 500
NUM_CUSTOMERS = 100    # Default: 50
ORDER_DATE_RANGE_DAYS = 180  # Default: 90
```

#### Modify Products

```python
PRODUCTS = [
    {"id": 1, "name": "Your Product", "category": "Your Category", "price": 99.99},
    # Add more products here
]
```

#### Adjust Business Rules

```python
TAX_RATE = 0.10  # Change tax rate (default: 8%)
FREE_SHIPPING_THRESHOLD = 50.00  # Lower free shipping threshold
```

---

## File Descriptions

### Configuration File

**`config.py`** (250 lines)
- Central configuration for entire pipeline
- Product catalog
- Business rules (tax, shipping)
- Directory paths
- Database settings

### Pipeline Scripts

**`01_generate_data.py`** (~150 lines)
- `generate_customers()` - Creates fake customers
- `generate_products()` - Loads product catalog
- `generate_orders()` - Creates random orders
- `save_data()` - Saves to CSV files

**`02_store_data.py`** (~130 lines)
- `create_tables()` - Creates database schema
- `create_indexes()` - Adds performance indexes
- `load_csv_to_table()` - Loads CSV to database

**`03_transform_data.py`** (~180 lines)
- `transform_daily_sales()` - Daily aggregations
- `transform_product_performance()` - Product metrics
- `transform_customer_summary()` - Customer analytics

**`04_serve_data.py`** (~150 lines)
- `export_daily_sales()` - Export to CSV
- `create_summary_report()` - Executive summary
- `create_api_endpoints()` - JSON API files

**`run_pipeline.py`** (~80 lines)
- Orchestrates all stages
- Handles errors
- Shows execution summary

---

## Output Files

### Raw Data (`data/raw/`)

**customers.csv**
```csv
customer_id,first_name,last_name,email,city,signup_date
1,James,Smith,james.smith@email.com,New York,2023-06-15
```

**products.csv**
```csv
id,name,category,price
1,Laptop Pro 15,Electronics,1299.99
```

**orders.csv**
```csv
order_id,order_date,customer_id,product_id,quantity,total,status
ORD000001,2024-10-15 14:23:00,5,3,2,539.98,completed
```

### Database (`database/ecommerce.db`)

SQLite database with 6 tables:
- `customers`, `products`, `orders` (raw data)
- `daily_sales`, `product_performance`, `customer_summary` (analytics)

### Processed Data (`data/processed/`)

Parquet files - compressed columnar format for analytics:
- Smaller file size than CSV
- Faster to read
- Used by modern data tools (Pandas, Spark)

### Exports (`data/exports/`)

**CSV Reports** - Open in Excel or BI tools

**JSON Files** - Use in web apps or APIs
```json
{
  "total_orders": 425,
  "total_revenue": 73542.89,
  "avg_order_value": 172.99,
  "top_product": "Laptop Pro 15"
}
```

---

## Troubleshooting

### Common Issues

#### Issue 1: "Module not found"

```bash
# Solution: Install requirements
pip install -r requirements.txt
```

#### Issue 2: "Permission denied"

```bash
# Solution: Check file permissions
chmod +x run_pipeline.py

# Or run with python explicitly
python run_pipeline.py
```

#### Issue 3: "Database is locked"

```bash
# Solution: Close any open database connections
# Make sure no other program has the database open
```

#### Issue 4: "File not found"

```bash
# Solution: Run from project root directory
cd simple-data-pipeline
python run_pipeline.py
```

#### Issue 5: Empty CSV files

```bash
# Solution: Check config.py settings
# Make sure NUM_ORDERS > 0
```

### Getting Help

**Check the logs**:
Each script prints detailed output. Look for `✗` symbols for errors.

**Verify data**:
```bash
# Check if files were created
ls data/raw/
ls database/
ls data/exports/

# Check record counts
sqlite3 database/ecommerce.db "SELECT COUNT(*) FROM orders;"
```

**Clean start**:
```bash
# Delete all generated data
rm -rf data/ database/

# Run pipeline again
python run_pipeline.py
```

---

## Customization

### Add a New Product Category

**Edit `config.py`**:
```python
PRODUCTS = [
    {"id": 21, "name": "Coffee Maker", "category": "Appliances", "price": 89.99},
    {"id": 22, "name": "Blender", "category": "Appliances", "price": 59.99},
]
```

### Create a New Transformation

**Edit `03_transform_data.py`**:
```python
def transform_category_performance(conn):
    """Calculate metrics by product category"""
    query = """
        SELECT 
            p.category,
            COUNT(o.order_id) as total_orders,
            SUM(o.total) as total_revenue
        FROM orders o
        JOIN products p ON o.product_id = p.id
        WHERE o.status = 'completed'
        GROUP BY p.category
    """
    df = pd.read_sql(query, conn)
    df.to_sql('category_performance', conn, if_exists='replace', index=False)
    return df

# Add to main():
category_perf = transform_category_performance(conn)
```

### Export to Different Format

**Edit `04_serve_data.py`**:
```python
def export_to_excel(conn):
    """Export all reports to Excel"""
    writer = pd.ExcelWriter('data/exports/analytics_report.xlsx')
    
    # Multiple sheets in one Excel file
    pd.read_sql("SELECT * FROM daily_sales", conn).to_excel(writer, sheet_name='Daily Sales')
    pd.read_sql("SELECT * FROM product_performance", conn).to_excel(writer, sheet_name='Products')
    
    writer.save()
```

### Change Date Range

**Edit `config.py`**:
```python
# Last 30 days only
ORDER_DATE_RANGE_DAYS = 30

# Last year
ORDER_DATE_RANGE_DAYS = 365
```

---

## Learning Path

### For Beginners

**Week 1**: Understanding the Pipeline
1. Run `run_pipeline.py` and observe output
2. Open CSV files in Excel
3. Read each Python file with comments

**Week 2**: Explore the Data
1. Query database with SQLite
2. Open Parquet files with pandas
3. Modify `config.py` parameters

**Week 3**: Customize
1. Add new products
2. Change business rules
3. Create new reports

### For Intermediate Users

**Extend the Pipeline**:
1. Add data quality checks
2. Implement error handling
3. Add logging to files
4. Create data visualizations

**Optimize Performance**:
1. Add more database indexes
2. Use batch processing
3. Profile slow queries

### For Advanced Users

**Production-Ready Features**:
1. Add Airflow for scheduling
2. Implement incremental loads
3. Add data validation tests
4. Create monitoring dashboards
5. Deploy to cloud (AWS/GCP)

---

## Key Concepts Explained

### ETL (Extract-Transform-Load)

**Extract**: Get data from sources
- In this pipeline: Generate fake data → CSV files

**Transform**: Clean and enrich data
- In this pipeline: Calculate metrics, create segments

**Load**: Store in destination
- In this pipeline: Load to database and export files

### Data Lake vs Data Warehouse

**Data Lake** (Raw data):
- `data/raw/` directory
- CSV files with original data
- Unchanged from source

**Data Warehouse** (Analytics):
- `daily_sales`, `product_performance` tables
- Aggregated and optimized for reporting
- Ready for business users

### File Formats

**CSV** - Human-readable, universal
- Good for: Small data, Excel, sharing
- Bad for: Large data, performance

**Parquet** - Columnar, compressed
- Good for: Large data, analytics, speed
- Bad for: Editing in Excel

**JSON** - Structured, hierarchical
- Good for: APIs, web apps, configs
- Bad for: Tabular data

---

## Next Steps

### After Completing This Pipeline

1. **Connect to BI Tool**: Import CSV exports to Tableau/Power BI
2. **Create Visualizations**: Use pandas/matplotlib to create charts
3. **Schedule Pipeline**: Run daily with cron or Task Scheduler
4. **Add Real Data**: Replace fake data with actual sources
5. **Scale Up**: Move to PostgreSQL, add more data

### Additional Resources

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **SQLite Tutorial**: https://www.sqlitetutorial.net/
- **Data Engineering Zoomcamp**: Free course on YouTube

---

## Summary

### What You've Built

A complete data engineering pipeline that:
- ✅ Generates realistic e-commerce data
- ✅ Stores in both database and files
- ✅ Transforms raw data into analytics
- ✅ Serves data in multiple formats
- ✅ Uses industry-standard tools

### Skills Learned

- Data generation and manipulation
- Database design and SQL
- ETL pipeline development
- File format handling
- Data aggregation and analytics
- Modular code organization

### Total Lines of Code

- Configuration: ~250 lines
- Pipeline scripts: ~600 lines
- **Total: ~850 lines of clean, documented Python**

---

## Support

For questions or issues:
1. Read the error message carefully
2. Check this documentation
3. Review the code comments
4. Verify your `config.py` settings

**Remember**: This is a learning tool. Experiment, break things, and learn!

🚀 **Happy Data Engineering!** 🚀