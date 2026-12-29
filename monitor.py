import requests

def fetch_production_tickets():
    url = "https://el-session-latest.onrender.com/api/tickets"
    r = requests.get(url, timeout=60)
    data = r.json()
    if not data:
        raise RuntimeError("No production tickets available.")
    return data

if __name__ == "__main__":
    tickets = fetch_production_tickets()
    print(f"Got {len(tickets)} tickets")
    print(tickets[:2])
