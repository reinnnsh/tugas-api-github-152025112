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

def tampilkan_profil(data):
    print("\n=== PROFIL GITHUB ===")
    print(f"Username (login) : {data.get('login', '-')}")
    print(f"Nama             : {data.get('name') or '-'}")
    print(f"Public Repos     : {data.get('public_repos', 0)}")
    print(f"Followers        : {data.get('followers', 0)}")
    print(f"Following        : {data.get('following', 0)}")
    print(f"Dibuat pada      : {data.get('created_at', '-')}")
