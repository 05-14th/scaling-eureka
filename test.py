import os
import requests

API_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjUzNDc4OTY1NSwiYWFpIjoxMSwidWlkIjo3Nzk4MTU5NCwiaWFkIjoiMjAyNS0wNy0wNFQwMDo0NjoyNi4wMDBaIiwicGVyIjoibWU6d3JpdGUiLCJhY3RpZCI6MzAyNTE1OTksInJnbiI6InVzZTEifQ.Q3BUdRfrPEYgCQRdsZk2Gsu-BUBhiL9n6ebSrm-8jAk"  # Replace with your Monday.com API token
API_URL = "https://api.monday.com/v2"

query = """
{
  users {
    id
    name
    email
  }
}
"""

headers = {
    "Authorization": API_TOKEN,
    "Content-Type": "application/json"
}

response = requests.post(
    API_URL,
    headers=headers,
    json={"query": query}
)

print(response.json())