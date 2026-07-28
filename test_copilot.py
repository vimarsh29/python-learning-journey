#A function to call API and return the result
def call_api(endpoint, params):
    import requests
    response = requests.get(endpoint, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "API call failed", "status_code": response.status_code}
