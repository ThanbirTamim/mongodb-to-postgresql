#!/usr/bin/env python3

"""
Import all PostgreSQL SQL files into a PostgreSQL database.
"""

import os
import subprocess

from config import (
    OUTPUT_FOLDER,
    POSTGRES_HOST,
    POSTGRES_PORT,
    POSTGRES_USER,
    POSTGRES_PASSWORD,
)

from utils import get_sql_files


def import_sql_file(database_name, sql_file):
    """
    Import a PostgreSQL SQL file.
    """

    print(f"\nImporting: {sql_file.name}")

    command = [
        "psql",
        "-h", POSTGRES_HOST,
        "-p", str(POSTGRES_PORT),
        "-U", POSTGRES_USER,
        "-d", database_name,
        "-f", str(sql_file),
    ]

    env = os.environ.copy()

    if POSTGRES_PASSWORD:
        env["PGPASSWORD"] = POSTGRES_PASSWORD

    subprocess.run(command, check=True, env=env)

    print(f"Imported: {sql_file.name}")


def main():

    database_name = input(
        "Enter PostgreSQL Database Name: "
    ).strip()

    sql_files = get_sql_files(OUTPUT_FOLDER)

    if not sql_files:
        print("No PostgreSQL SQL files found.")
        return

    print(f"\nFound {len(sql_files)} SQL file(s).\n")

    for sql_file in sql_files:
        import_sql_file(database_name, sql_file)

    print("\n===================================")
    print("All files imported successfully.")
    print("===================================")


if __name__ == "__main__":
    main()