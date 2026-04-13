import requests

def check_http(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return True, f"Status: {response.status_code}"
        else:
            return False, f"Status: {response.status_code}"
    except Exception as e:
        return False, str(e)