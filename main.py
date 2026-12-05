import requests


def ambil_user(username):
    url = f"https://api.github.com/users/{username}"
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as e:
        print(f"Terjadi kesalahan saat mengambil data user: {e}")
        return None

    if response.status_code == 200:
        return response.json()
    return None
