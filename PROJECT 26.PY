import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=10)
    data = response.json()
    if response.status_code==200: 
         print("Name:", data["name"])
    else:
        print("not found")

except requests.exceptions.RequestException as error:
    print("API Error:", error)
