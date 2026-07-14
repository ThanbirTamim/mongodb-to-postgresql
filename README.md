# MongoDB to PostgreSQL

Convert MongoDB JSON files into PostgreSQL SQL files and import them into a PostgreSQL database.

---

## Project Structure

```text
mongodb-to-postgresql/
│
├── input_json/
│   └── *.json
│
├── output_postgresql/
│   └── *.sql
│
├── logs/
│
├── mongodb_to_postgresql.py
├── import_to_postgresql.py
├── config.py
├── utils.py
├── requirements.txt
└── README.md
```

---

## Requirements

- Python 3.12+
- Homebrew (macOS)
- PostgreSQL 17+
- MongoDB JSON Export Files

> **MongoDB server is NOT required.** Only exported JSON files are needed.

---

## Install PostgreSQL

```bash
brew install postgresql@17
```

Start PostgreSQL:

```bash
brew services start postgresql@17
```

Verify:

```bash
psql --version
```

---

## Create Python Environment

Create virtual environment:

```bash
uv venv
```

Activate:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

---

## Configure Project

Update PostgreSQL connection information in `config.py`.

Example:

```python
POSTGRES_HOST = "localhost"
POSTGRES_PORT = 5432
POSTGRES_USER = "sheikhthanbiralam"
POSTGRES_PASSWORD = ""
```

---

## Input

Copy MongoDB JSON files into:

```text
input_json/
```

Example:

```text
input_json/
├── inventory.json
├── users.json
└── orders.json
```

---

## Convert JSON to PostgreSQL SQL

Run:

```bash
python mongodb_to_postgresql.py
```

Generated SQL files will be saved to:

```text
output_postgresql/
```

---

## Create PostgreSQL Database

Example:

```bash
createdb test_database
```

---

## Import SQL Files

Run:

```bash
python import_to_postgresql.py
```

Enter the database name:

```text
Enter PostgreSQL Database Name:
test_database
```

All SQL files inside `output_postgresql/` will be imported automatically.

---

## Verify

Connect to PostgreSQL:

```bash
psql -U sheikhthanbiralam -d test_database
```

Show tables:

```sql
\dt
```

Exit:

```sql
\q
```

---

## Workflow

```text
MongoDB JSON
      │
      ▼
input_json/
      │
      ▼
mongodb_to_postgresql.py
      │
      ▼
output_postgresql/
      │
      ▼
import_to_postgresql.py
      │
      ▼
PostgreSQL Database
```