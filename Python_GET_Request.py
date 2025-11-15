'''
### BASIC GET REQUEST FROM A PUBLIC API
'''
import requests
api_url = "https://jsonplaceholder.typicode.com/users/1"

#dictionary of kv pairs for query string
params = {
    'userId': 5,
    '_limit': 3
}

try:
    #1. import the data
    response = requests.get(api_url)
    #2. raise status
    response.raise_for_status()
    #3. Parse data into a python dict
    user_data = response.json()
    #4. print the data
    print(f"success")
    print(f"name: {user_data['name']}")
    print(f"email: {user_data['email']}")

except requests.exceptions.ConnectionError as errconn:
    print(f"connection error {errconn}")
except requests.exceptions.HTTPError as errhttp:
    print(f"HTTP error {errhttp}")
except requests.exceptions.RequestException as errreq:
    print(f"Request Exception {errreq}")
except requests.exceptions.Timeout as errtim:
    print(f"Timeout {errtim}")