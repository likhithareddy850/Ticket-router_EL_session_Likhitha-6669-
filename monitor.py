import requests, time

def fetch_production_tickets():
    url = "https://el-session-latest.onrender.com/api/tickets"
    # Render wake up kosam 3 sarlu try chey
    for attempt in range(3):
        try:
            print(f"Try {attempt+1}/3 - waiting for Render to wake up...")
            r = requests.get(url, timeout=120)
            data = r.json()
            if not data:
                raise RuntimeError("No production tickets available.")
            return data
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            if attempt < 2:
                print("30 sec wait chesi malli try chesthunna...")
                time.sleep(30)
            else:
                raise

if __name__ == "__main__":
    tickets = fetch_production_tickets()
    print(f"Got {len(tickets)} tickets")
    print(tickets[:2])
