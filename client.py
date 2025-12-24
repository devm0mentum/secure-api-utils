import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def build_client(timeout=10):
    session = requests.Session()

    retries = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[500, 502, 503, 504]
    )

    session.mount("https://", HTTPAdapter(max_retries=retries))
    session.timeout = timeout
    return session

if __name__ == "__main__":
    client = build_client()
    resp = client.get("https://api.github.com")
    print(resp.status_code)
