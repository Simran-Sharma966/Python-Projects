import requests


res = requests.get("https://opentdb.com/api.php?amount=50&category=26&difficulty=hard&type=multip")
res.raise_for_status()
data = res.json()
print(data)

    


