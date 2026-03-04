import requests

url="https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Premier post :", data[0])
else:
    print("Erreur :", response.status_code)