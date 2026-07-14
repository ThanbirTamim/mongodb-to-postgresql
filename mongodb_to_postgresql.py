import json
from pathlib import Path
from config import INPUT_FOLDER, OUTPUT_FOLDER
from utils import create_directory, get_json_files

def extract_date(value):
    """
    Extract MongoDB date value.
    """

    if isinstance(value, dict) and "$date" in value:
        return value["$date"]

    return value


def write_sql_file(output_file, sql):
    """
    Write generated SQL to a file.
    """

    output_file = Path(output_file)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(sql)

    print(f"Saved: {output_file}")


def table_name_from_file(file_path):
    """
    Convert JSON filename to PostgreSQL table name.

    Example:
        users.json -> users
        inventory-items.json -> inventory_items
    """

    table_name = Path(file_path).stem

    table_name = table_name.replace("-", "_")
    table_name = table_name.replace(" ", "_")

    return table_name.lower()

def extract_oid(value):
    """
    Extract MongoDB ObjectId.
    """

    if isinstance(value, dict) and "$oid" in value:
        return value["$oid"]

    return value


def escape_string(text):
    """
    Escape single quotes for PostgreSQL.
    """

    return str(text).replace("'", "''")


def convert_value(value):
    """
    Convert Python value into PostgreSQL compatible value.
    """

    if value is None:
        return "NULL"

    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"

    if isinstance(value, (int, float)):
        return str(value)

    # MongoDB ObjectId
    if isinstance(value, dict):

        if "$oid" in value:
            return f"'{escape_string(extract_oid(value))}'"

        if "$date" in value:
            return f"'{escape_string(value['$date'])}'"

        return f"'{escape_string(json.dumps(value))}'::jsonb"

    # Array
    if isinstance(value, list):
        return f"'{escape_string(json.dumps(value))}'::jsonb"

    # String
    return f"'{escape_string(value)}'"


def generate_create_table_sql(table_name, schema):
    """
    Generate CREATE TABLE statement.
    """

    sql = f"CREATE TABLE IF NOT EXISTS {table_name} (\n"

    columns = []

    for column_name, data_type in schema.items():
        columns.append(f'    "{column_name}" {data_type}')

    sql += ",\n".join(columns)

    sql += "\n);\n\n"

    return sql


def generate_insert_sql(table_name, records):
    """
    Generate INSERT statements.
    """

    sql = ""

    for record in records:

        columns = []
        values = []

        for key, value in record.items():

            columns.append(f'"{key}"')
            values.append(convert_value(value))

        sql += (
            f'INSERT INTO {table_name} '
            f'({", ".join(columns)})\n'
            f'VALUES ({", ".join(values)});\n\n'
        )

    return sql

def infer_data_type(value):
    """
    Infer PostgreSQL data type from a Python value.
    """

    if value is None:
        return "TEXT"

    if isinstance(value, bool):
        return "BOOLEAN"

    if isinstance(value, int):
        return "INTEGER"

    if isinstance(value, float):
        return "DOUBLE PRECISION"

    if isinstance(value, str):
        return "TEXT"

    if isinstance(value, list):
        return "JSONB"

    if isinstance(value, dict):

        if "$oid" in value:
            return "TEXT"

        if "$date" in value:
            return "TIMESTAMP"

        return "JSONB"

    return "TEXT"


def infer_schema(records):
    """
    Build PostgreSQL schema dynamically from JSON records.
    """

    schema = {}

    for record in records:

        for key, value in record.items():

            if key not in schema:
                schema[key] = infer_data_type(value)

    return schema


def convert_json_to_postgresql(json_file: Path):
    """
    Read one MongoDB JSON file and convert it into PostgreSQL SQL.
    """

    print(f"\nProcessing: {json_file.name}")

    with open(json_file, "r", encoding="utf-8") as file:
        records = json.load(file)

    if not records:
        print("Empty JSON file.")
        return

    table_name = table_name_from_file(json_file)

    schema = infer_schema(records)

    print(f"Table Name : {table_name}")
    print("Detected Schema:")

    for column, datatype in schema.items():
        print(f"  {column} -> {datatype}")

    create_table_sql = generate_create_table_sql(table_name, schema)
    insert_sql = generate_insert_sql(table_name, records)

    final_sql = create_table_sql + insert_sql

    output_file = OUTPUT_FOLDER / f"{table_name}.sql"

    write_sql_file(output_file, final_sql)


def process_json_files():
    """
    Process every JSON file inside input_json folder.
    """

    json_files = get_json_files(INPUT_FOLDER)

    if not json_files:
        print("No JSON files found.")
        return

    print(f"Found {len(json_files)} JSON file(s).\n")

    for json_file in json_files:
        convert_json_to_postgresql(json_file)





def main():
    """
    Application entry point.
    """

    create_directory(OUTPUT_FOLDER)

    process_json_files()

    print("\nDone.")


if __name__ == "__main__":
    main()