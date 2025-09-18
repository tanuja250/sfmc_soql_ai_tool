# data_extensions.py

# Define the schemas of your Data Extensions (like tables)
SFMC_SCHEMA = {
    "VehicleData": {
        "VehicleID": "Number (Primary Key)",
        "VIN": "Text (Unique)",
        "Make": "Text",
        "Model": "Text",
        "Year": "Number",
        "Color": "Text",
        "CustomerID": "Number",
        "PurchaseDate": "Date"
    },
    "CustomerData": {
        "CustomerID": "Number (Primary Key)",
        "FirstName": "Text",
        "LastName": "Text",
        "EmailAddress": "Email",
        "PhoneNumber": "Text",
        "City": "Text",
        "State": "Text"
    },
    "PurchaseHistory": {
        "PurchaseID": "Number (Primary Key)",
        "CustomerID": "Number (Foreign Key to CustomerData)",
        "VehicleID": "Number (Foreign Key to VehicleData)",
        "PurchaseAmount": "Decimal",
        "PurchaseDate": "Date"
    }
}

# General SFMC SOQL context
SFMC_CONTEXT = """
Salesforce Marketing Cloud (SFMC) SOQL queries are used in Query Activities.
Queries start with SELECT and can use FROM, WHERE, JOIN, GROUP BY, ORDER BY.
AS is used to rename columns.
Common functions: COUNT(), SUM(), AVG(), MIN(), MAX(), DISTINCT.
Dates are usually YYYY-MM-DD HH:MM:SS.
Give only the query in response and nothing else.
Do not hallucinate on things you dont have exact information.
Make sure the query you return doesnt have any syntax error
"""

# Function to get readable schema for any Data Extension
def get_de_schema_string(de_name):
    schema = SFMC_SCHEMA.get(de_name)
    if not schema:
        return f"Schema for Data Extension '{de_name}' not found."
    
    schema_str = f"Schema for Data Extension '{de_name}':\n"
    for col, type in schema.items():
        schema_str += f"- {col} ({type})\n"
    return schema_str
