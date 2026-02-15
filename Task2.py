
# =========================
# Task 2 - Web Vulnerability Scanner
# =========================

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


# -------------------------
# 1) Get all forms from URL
# -------------------------
def get_forms(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.find_all("form")
    except:
        return []


# -------------------------
# 2) Extract form details
# -------------------------
def get_form_details(form):
    details = {}

    # get form action (where data is sent)
    action = form.attrs.get("action")
    method = form.attrs.get("method", "get").lower()

    inputs = []

    for input_tag in form.find_all("input"):
        input_type = input_tag.attrs.get("type", "text")
        name = input_tag.attrs.get("name")

        inputs.append({
            "type": input_type,
            "name": name
        })

    details["action"] = action
    details["method"] = method
    details["inputs"] = inputs

    return details


# -------------------------
# 3) Submit form
# -------------------------
def submit_form(form_details, url, value):
    target_url = urljoin(url, form_details["action"])

    data = {}

    for input in form_details["inputs"]:
        if input["type"] == "text" or input["type"] == "search":
            data[input["name"]] = value
        else:
            data[input["name"]] = "test"

    try:
        if form_details["method"] == "post":
            return requests.post(target_url, data=data)
        else:
            return requests.get(target_url, params=data)
    except:
        return None


# -------------------------
# 4) Check SQL Injection
# -------------------------
def scan_sql_injection(url):
    print("\n[+] Checking SQL Injection...")

    # payloads
    payloads = ["'", "\"", "' OR '1'='1"]

    for payload in payloads:
        test_url = url + payload

        try:
            response = requests.get(test_url)

            errors = ["sql", "syntax", "mysql", "error"]

            for error in errors:
                if error in response.text.lower():
                    print(f"[VULNERABLE] SQL Injection possible at: {test_url}")
                    return

        except:
            pass

    print("[SAFE] No SQL Injection detected in URL")


# -------------------------
# 5) Check XSS
# -------------------------
def scan_xss(url):
    print("\n[+] Checking XSS...")

    forms = get_forms(url)

    print(f"[+] Found {len(forms)} forms")

    xss_payload = "<script>alert('XSS')</script>"

    for form in forms:
        details = get_form_details(form)

        response = submit_form(details, url, xss_payload)

        if response and xss_payload in response.text:
            print("[VULNERABLE] XSS detected!")
            return

    print("[SAFE] No XSS detected")


# -------------------------
# 6) Main function
# -------------------------
def main():
    print("=== Web Vulnerability Scanner ===")

    url = input("Enter URL (with http/https): ")

    scan_sql_injection(url)
    scan_xss(url)


# -------------------------
# Run program
# -------------------------
if __name__ == "__main__":
    main()
