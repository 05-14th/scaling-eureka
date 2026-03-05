import requests
import json

# === CONFIGURATION ===
API_KEY = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjUzNDc4OTY1NSwiYWFpIjoxMSwidWlkIjo3Nzk4MTU5NCwiaWFkIjoiMjAyNS0wNy0wNFQwMDo0NjoyNi4wMDBaIiwicGVyIjoibWU6d3JpdGUiLCJhY3RpZCI6MzAyNTE1OTksInJnbiI6InVzZTEifQ.Q3BUdRfrPEYgCQRdsZk2Gsu-BUBhiL9n6ebSrm-8jAk"  # Replace with your Monday.com API token
API_URL = "https://api.monday.com/v2"

# === GraphQL Query ===
# Example: Get first 5 boards and their names
query = """
{
  boards(ids: 9519463278) {
    name
    items_page(limit: 500) {
      items {
        id
        name
        column_values(ids: ["text_mkshzsyk", "text_mkshbqaz", "text_mkshzh63"]) {
          text
        }
      }
    }
  }
}
"""
def run_query(query_str):
    """Send a GraphQL query to Monday.com API."""
    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(API_URL, json={"query": query_str}, headers=headers)
        response.raise_for_status()  # Raise error for HTTP issues
        data = response.json()
        
        # Check for GraphQL errors
        if "errors" in data:
            print("GraphQL Errors:", data["errors"])
            return None
        
        return data["data"]
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None

if __name__ == "__main__":
    result = run_query(query)
    if result:
        print(json.dumps(result, indent=2))

