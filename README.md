# Stock Trading Performance Lab

A sample Stock Trading API built with **FastAPI** and **PostgreSQL**, with performance testing implemented using **Apache JMeter**.

This project demonstrates API development, database integration, and HTTP performance testing through different virtual-user scenarios.

## Project Objectives

- Build a sample Stock Trading REST API using FastAPI.
- Integrate stock data with PostgreSQL.
- Create and execute HTTP performance test plans using Apache JMeter.
- Measure response time, throughput, error rate, and percentiles.
- Generate HTML performance test dashboards for reporting and analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| PostgreSQL | Stock data storage |
| Psycopg | PostgreSQL database driver |
| Apache JMeter 5.6.3 | API performance testing |
| HTML Dashboard | Performance test reporting |

## Project Structure

```text
stock-trading-performance-lab/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── database.py
├── database/
│   └── schema.sql
├── jmeter/
│   └── stock-api-postgresql-test.jmx
├── reports/
│   ├── 5vu/
│   ├── 10vu/
│   ├── 20vu/
│   └── 30vu/
├── result/
│   └── performance-summary.csv
├── .env.example
├── .gitignore
├── README.md
└── test_db.py
```

## Prerequisites

- Python 3.10 or later
- PostgreSQL
- Apache JMeter 5.6.3
- Java runtime compatible with your JMeter version

## Installation and Configuration

### 1. Clone the repository

```bash
git clone https://github.com/wawan95/stock-trading-performance-lab.git
cd stock-trading-performance-lab
```

### 2. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
python -m pip install fastapi "uvicorn[standard]" "psycopg[binary]" python-dotenv
```

### 4. Configure environment variables

Copy the example configuration:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your local PostgreSQL credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=stock_trading_lab
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Do not commit your actual `.env` file or database credentials.

### 5. Configure PostgreSQL

Create a database named:

```text
stock_trading_lab
```

Execute the SQL script in `database/schema.sql` using pgAdmin or psql to create and populate the stock table.

### 6. Test the database connection

```bash
python test_db.py
```

Expected output:

```text
PostgreSQL connection successful!
PostgreSQL ...
```

## Running the FastAPI Application

Start the API:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

API base URL:

```text
http://127.0.0.1:8000
```

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health` | Health check |
| GET | `/api/stocks` | Retrieve available stocks |
| GET | `/api/stocks/{symbol}` | Retrieve stock by symbol |
| GET | `/api/portfolio/{user_id}` | Retrieve simulated portfolio |
| GET | `/api/orders` | Retrieve simulated orders |
| POST | `/api/orders` | Submit a simulated order |

**Implementation note:** Stock information is retrieved from PostgreSQL. Portfolio holdings and order records are simulated in application memory. This is a learning and performance-testing project, not a production trading platform.

## Performance Testing with Apache JMeter

The JMeter test plan is available at:

```text
jmeter/stock-api-postgresql-test.jmx
```

The test plan targets:

```text
GET http://127.0.0.1:8000/api/stocks/BBCA
```

### Test Scenarios

The project uses the following virtual-user scenarios:

| Scenario | Virtual Users |
|---|---:|
| Load Test | 5 |
| Load Test | 10 |
| Load Test | 20 |
| Load Test | 30 |

The test plan uses a 5-second ramp-up and 10 iterations. The number of virtual users is configured in the JMeter Thread Group.

### 1. Configure the JMeter Test Plan

1. Start the FastAPI application.
2. Open `stock-api-postgresql-test.jmx` in JMeter GUI.
3. Select the Thread Group.
4. Configure the Number of Threads (Users), Ramp-Up Period, and Loop Count.
5. Save the test plan.

For this project, the maximum tested load is 30 virtual users on the local development machine.

### 2. Run JMeter in Non-GUI Mode

For performance testing, execute JMeter in command-line mode rather than GUI mode.

Example for 30 virtual users on Windows PowerShell:

```powershell
.\jmeter.bat -n `
  -t "C:\laragon\www\stock-trading-performance-lab\jmeter\stock-api-postgresql-test.jmx" `
  -l "C:\laragon\www\stock-trading-performance-lab\result\results-postgresql-30vu.jtl"
```

Options:

- `-n`: Run JMeter in non-GUI mode.
- `-t`: Specify the JMeter test plan (`.jmx`).
- `-l`: Save test results to a JTL file.

The virtual-user count is read from the saved Thread Group configuration in the JMX file.

### 3. Generate the HTML Dashboard

You can generate the HTML report directly after the test:

```powershell
.\jmeter.bat -n `
  -t "C:\laragon\www\stock-trading-performance-lab\jmeter\stock-api-postgresql-test.jmx" `
  -l "C:\laragon\www\stock-trading-performance-lab\result\results-postgresql-30vu.jtl" `
  -e `
  -o "C:\laragon\www\stock-trading-performance-lab\reports\30vu"
```

Options:

- `-e`: Generate the HTML dashboard after the test.
- `-o`: Specify the output directory for the HTML dashboard.

**Important:** The report output directory must not already exist or must be empty. Use a different directory name for each new report run.

### 4. Generate HTML from an Existing JTL File

If the performance test has already finished and you only want to generate the report:

```powershell
.\jmeter.bat -g `
  "C:\laragon\www\stock-trading-performance-lab\result\results-postgresql-30vu.jtl" `
  -o "C:\laragon\www\stock-trading-performance-lab\reports\30vu"
```

### 5. View the HTML Dashboard

Open the generated report:

```powershell
Start-Process "C:\laragon\www\stock-trading-performance-lab\reports\30vu\index.html"
```

The HTML dashboard contains performance metrics and visualizations such as:

- APDEX
- Total requests and error rate
- Average response time
- Response time percentiles
- Throughput
- Active threads over time
- Response time graphs

## Performance Metrics

The following metrics are used to evaluate API performance:

| Metric | Description |
|---|---|
| Average Response Time | Average time taken to process requests |
| P90 / P95 / P99 | Response-time percentiles |
| Throughput | Number of requests processed per second |
| Error Rate | Percentage of failed requests |
| APDEX | Application performance satisfaction score |

## Sample Test Result

Example result from the local PostgreSQL-backed API test:

| Metric | Result |
|---|---:|
| Virtual Users | 30 |
| Total Samples | 300 |
| Average Response Time | 66.34 ms |
| Median Response Time | 55 ms |
| P90 | 150 ms |
| P95 | 157 ms |
| P99 | 167.99 ms |
| Error Rate | 0% |
| Throughput | 57.01 requests/sec |
| APDEX | 1.000 |

These results were collected in a local development environment using a short test run. They should not be interpreted as production capacity or a production SLA.

## Limitations

- This is a sample API for learning and performance-testing purposes.
- Portfolio and order data are simulated in application memory.
- Tests run against a local API and PostgreSQL instance.
- The current test scenarios are limited to a maximum of 30 virtual users on the development laptop.
- Results may vary depending on hardware, database configuration, and test conditions.

## Author

**Sugeng Kurniawan**

- GitHub: [@wawan95](https://github.com/wawan95)
- LinkedIn: [Sugeng Kurniawan](https://www.linkedin.com/in/sugeng-kurniawan/)

