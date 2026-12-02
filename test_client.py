import requests

payload = {"taille": 120, "chambres": 3, "jardin": 1}
r = requests.post("http://20.19.81.140:8001/predict", json=payload)
print(r.status_code, r.json())