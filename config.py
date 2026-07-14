"""
config.py

Application configuration for the MongoDB to PostgreSQL migration tool.
"""

from pathlib import Path


# ==========================================================
# Project Paths
# ==========================================================

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent

# Default input folder containing MongoDB JSON files
INPUT_FOLDER = PROJECT_ROOT / "input_json"

# Default output folder for generated PostgreSQL SQL files
OUTPUT_FOLDER = PROJECT_ROOT / "output_postgresql"

# Log folder
LOG_FOLDER = PROJECT_ROOT / "logs"


# ==========================================================
# PostgreSQL Configuration
# ==========================================================

POSTGRES_HOST = "localhost"
POSTGRES_PORT = 5432
POSTGRES_USER = "sheikhthanbiralam"
POSTGRES_PASSWORD = ""


# ==========================================================
# Executable Names
# ==========================================================

PSQL_COMMAND = "psql"
CREATEDB_COMMAND = "createdb"
DROPDB_COMMAND = "dropdb"


# ==========================================================
# File Extensions
# ==========================================================

INPUT_EXTENSION = ".json"
OUTPUT_EXTENSION = ".sql"


# ==========================================================
# PostgreSQL Settings
# ==========================================================

# Store nested objects and arrays as JSONB
USE_JSONB = True

# Use INSERT statements (False = generate COPY statements)
USE_INSERT_STATEMENTS = True


# ==========================================================
# Application Settings
# ==========================================================

# Overwrite existing output files
OVERWRITE_OUTPUT = True

# Enable verbose logging
VERBOSE = True