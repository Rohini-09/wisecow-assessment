
import requests
import os
import platform
from datetime import datetime

def check_application(url):
    print("=" * 50)
    print("       APPLICATION HEALTH CHECKER")
    print("=" * 50)

    print(f"Checking URL: {url}")

    # Locate the local CA certificate for Wisecow
    if platform.system() == "Windows":
        ca_file = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "ca.crt")
        )
    else:
        ca_file = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "ca.crt")
        )

    try:
        verify_setting = ca_file if os.path.exists(ca_file) else True

        response = requests.get(
            url,
            timeout=10,
            verify=verify_setting
        )

        status_code = response.status_code

        if 200 <= status_code < 400:
            print("\nApplication Status: UP")
        else:
            print("\nApplication Status: DOWN")

        print(f"HTTP Status Code: {status_code}")

    except requests.exceptions.RequestException as error:
        print("\nApplication Status: DOWN")
        print("Reason: Application is unavailable or not responding.")
        print(f"Details: {error}")

    print(f"\nCheck Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)


if __name__ == "__main__":
    application_url = input("Enter application URL: ").strip()

    if not application_url.startswith(("http://", "https://")):
        application_url = "https://" + application_url

    check_application(application_url)
