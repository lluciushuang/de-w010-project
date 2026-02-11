# Simple Data Engineering Pipeline

## 📖 Table of Contents

1. [Overview](#overview)
2. [Pre-requisites](#pre-requisites)
3. [Running the Application with Docker](#running-the-application-with-docker)
4. [Data Pipeline Stages](#data-pipeline-stages)

---

## Overview

### What Is This Project?

This project is a **beginner-friendly data engineering pipeline** designed to demonstrate how e-commerce order data moves through the complete data lifecycle:

```
Generate → Store → Transform → Serve
```

All services are fully containerized using **Docker**, ensuring a consistent setup across different operating systems.

---

### Learning Flow

1. Guided, hands-on practice during class
2. Independent practice at home
3. Assignment and report submission

---

## Pre-requisites

### Git

Git is required to download and manage the course materials.
Refer to the [Git tutorial](./tutorial-git.md) if you have not learned Git yet.

---

### Docker

Docker allows the application and its dependencies to run consistently on any machine.
Refer to the [Docker tutorial](./tutorial-docker.md) if you have not learned Docker yet.

---

## Running the Application with Docker

### Step 3: Run PostgreSQL and the Application Using Docker Compose

Move to directory `simple-data-pipeline`

```bash
cd ../simple-data-pipeline

```

Refer to the official Docker Compose documentation:
[https://docs.docker.com/reference/cli/docker/compose/](https://docs.docker.com/reference/cli/docker/compose/)

#### Start All Services

```bash
docker compose -f container/docker-compose.yml up
```

**Result**:

![](../week-1-introduction/assets/dd-container-alive-2.png)

View running containers in Docker Desktop:

![](../week-1-introduction/assets/dd-container-alive.png)

---

#### 📝 Assignment #1

1. Check the container status:

  ```bash
  docker compose -f container/docker-compose.yml ps
  ```
  screenshot the result.

---

## Data Pipeline Stages

---

### Stage 1: Data Generation

**File**: `01_generate_data.py`

**What it does**:

* Generates fake customers (default: 50)
* Creates a product catalog (20 products)
* Generates random orders (default: 500)
* Saves all data to CSV files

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

![](../week-1-introduction/assets/01_generate_data.png)

**Customization**
Edit `config.py` to change:

* `NUM_ORDERS` – number of orders to generate
* `NUM_CUSTOMERS` – number of customers
* `ORDER_DATE_RANGE_DAYS` – date range for orders

---

#### 📝 Assignment #2
1. List all tables involved in Data Generation step, 
2. Draw a simple ER diagram showing:
  * `customers`
  * `products`
  * `orders`
  Explain: their primary keys and foreign keys

---

### Stage 2: Data Storage

**File**: `02_store_data.py`

**What it does**:

* Creates database tables
* Loads CSV data into PostgreSQL
* Creates indexes for better performance

**Tables created**:

* `customers` – customer records
* `products` – product catalog
* `orders` – order transactions

**Run standalone**:

```bash
docker compose -f container/docker-compose.yml run pipeline python 02_store_data.py
```

**Output**:

![](../week-1-introduction/assets/02_store_data.png)

---

#### Option 1: Using pgAdmin (Web UI)

```bash
docker compose -f container/docker-compose.yml --profile tools up -d pgadmin
```

![](../week-1-introduction/assets/02_store_data_view_pgadmin.png)

```
Open browser: http://localhost:5050
Login:
  Email: admin@dataeng.com
  Password: admin123

Add server connection:
  Host: host.docker.internal
  Port: 5432
  Database: ecommerce
  Username: dataeng
  Password: dataeng123
```

see video to create server [here](../week-1-introduction/assets/pgadmin-create-servers.mp4)

---

#### Option 2: From Your Host Machine (psql or DBeaver)

```bash
psql -h localhost -p 5432 -U dataeng -d ecommerce
```

![](../week-1-introduction/assets/pg-psql-connect.png)

---

#### 📝 Assignment #3

1. Why is the database host different when:
  * accessing PostgreSQL from **pgAdmin** (`host.docker.internal`)
  * accessing from your **host machine** (`localhost`)?

---

### Stage 3: Data Transformation

**File**: `03_transform_data.py`

**What it does**:

* Aggregates daily sales metrics
* Calculates product performance
* Creates customer segments (Bronze / Silver / Gold)
* Stores results in the database

**Run standalone**:

```bash
docker compose -f container/docker-compose.yml run pipeline python 03_transform_data.py
```

**Output**:

![](../week-1-introduction/assets/03_transform_data.png)

**Analytics tables created**:

* `daily_sales` – daily aggregated metrics
* `product_performance` – product analytics
* `customer_summary` – customer lifetime metrics

**Example query**:

```sql
SELECT product_name, total_revenue
FROM product_performance
ORDER BY total_revenue DESC
LIMIT 5;
```

#### 📝 Assignment #4

1. Write SQL queries that access `daily_sales`, `product_performance` and `customer_summary`. Provide  screenshots from pgadmin SQL editor or Dbeaver

---

### Stage 4: Data Serving & Visualization

This stage uses **Metabase** to visualize analytics data directly from PostgreSQL.

![](../week-1-introduction/assets/pg-skipped-init.png)

If PostgreSQL skipped database initialization, create the Metabase database manually:

```bash
docker compose -f container/docker-compose.yml exec postgres \
psql -U dataeng -d ecommerce -c "CREATE DATABASE metabase;"
```

Start Metabase:

```bash
docker compose -f container/docker-compose.yml --profile tools up -d metabase
```

Access Metabase:

* [http://localhost:3000](http://localhost:3000)

---

#### 📝 Assignment #5

1. Create a Metabase dashboard with at least 4 charts:
  * Line chart: daily revenue
  * Bar chart: revenue by category
  * Table: top products
  * Pie or bar chart: customer segments

---

🚀 **Happy Data Engineering!** 🚀