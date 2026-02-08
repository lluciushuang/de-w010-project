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


---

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

---

## Support

For questions or issues:
1. Read the error message carefully
2. Check this documentation
3. Review the code comments
4. Verify your `config.py` settings

**Remember**: This is a learning tool. Experiment, break things, and learn!
