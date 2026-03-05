import os
import json
import requests
from datetime import datetime

# TODO
# 1. Make a GUI, PYUI Builder
# 2. Include updating created data
# 3. Make Environment for safe version control
# 4. Add Account Features
# 5. Integrate AI and Location gathering for Automated data generation

#API_URL = "https://api.monday.com/v2"
API_TOKEN = os.environ["MONDAY_API_TOKEN"]  # or paste your token (not recommended)
#API_TOKEN = ""  # Replace with your Monday.com API token
API_URL = "https://api.monday.com/v2"
BOARD_ID = 9519463278 # <-- your board id
GROUP_ID = "topics"   # <-- your group id (like "topics" or "new_group123")

# Temporary Input
ITEM_NAME = str(input("Item ID: "))
business_name = str(input("Business Name: "))
address = str(input("Address: "))
tenant_name = str(input("Tenant Name: "))

today = datetime.now().strftime("%Y-%m-%d")

# Optional: set column values. Keys must be column IDs, not column names.
column_values = {
    "person": {
        "personsAndTeams": [
            {
                "id": 77981594,
                "kind": "person"
            },
            {
                "id": 82457693,
                "kind": "person"
            }
        ]
    },
    "status": {"label": "Buy Tenant"},     # Status column
    "text_mkshzsyk": f"{business_name}",   # Business Name 1
    "text_mkshbqaz": f"{address}",         # Address
    "text_mkshzh63": f"{tenant_name}",     # Tenant Name
    "text_mksh30hc": f"{business_name}",    # Business Name 2
    "date_mkshtx1" : {"date": today}     # Created Date
}

query = """
mutation ($board_id: ID!, $group_id: String!, $item_name: String!, $column_values: JSON!) {
  create_item(board_id: $board_id, group_id: $group_id, item_name: $item_name, column_values: $column_values) {
    id
    name
  }
}
"""

variables = {
    "board_id": str(BOARD_ID),
    "group_id": GROUP_ID,
    "item_name": ITEM_NAME,
    # monday expects this as a JSON string inside the GraphQL variable
    "column_values": json.dumps(column_values),
}

headers = {
    "Authorization": API_TOKEN,
    "Content-Type": "application/json",
}

resp = requests.post(API_URL, headers=headers, json={"query": query, "variables": variables})
data = resp.json()

if "errors" in data:
    raise RuntimeError(data["errors"])

print("Created:", data["data"]["create_item"])