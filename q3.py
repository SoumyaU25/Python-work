import requests
import time

# List of URLs to monitor
urls = [
    "http://www.example.com/nonexistentpage",
    "http://httpstat.us/404",
    "http://httpstat.us/500",
    "https://www.google.com/"
]

while True:
    
    for url in urls:

        print(f"\nChecking URL: {url}")

        try:
            response = requests.get(url)
            status_code = response.status_code

            print(f"Status Code: {status_code}")

            if 400 <= status_code < 500:
                print(f"ALERT: 4xx error encountered for URL: {url}")

            elif 500 <= status_code < 600:
                print(f"ALERT: 5xx error encountered for URL: {url}")

            else:
                print("The website is UP and running.")

        except requests.exceptions.RequestException:
            print(f"ERROR: Unable to connect to {url}")

    print("\nWaiting 10 seconds before next check...\n")
    time.sleep(10)