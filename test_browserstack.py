"""
Cross-Browser Testing with BrowserStack Selenium Grid
Application Under Test: https://the-internet.herokuapp.com/login

This script runs the SAME login test across Chrome, Firefox, Safari, and Edge
using BrowserStack's remote Selenium Grid.

Requires a free BrowserStack account:
  1. Sign up at https://www.browserstack.com/users/sign_up
  2. Get your Username + Access Key from https://www.browserstack.com/accounts/settings
  3. Set them as environment variables before running:
       export BROWSERSTACK_USERNAME="your_username"
       export BROWSERSTACK_ACCESS_KEY="your_access_key"

Run with:  pytest test_browserstack.py -v
"""

import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BROWSERSTACK_USERNAME = os.environ.get("BROWSERSTACK_USERNAME", "YOUR_USERNAME")
BROWSERSTACK_ACCESS_KEY = os.environ.get("BROWSERSTACK_ACCESS_KEY", "YOUR_ACCESS_KEY")
BROWSERSTACK_URL = f"https://{BROWSERSTACK_USERNAME}:{BROWSERSTACK_ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

LOGIN_URL = "https://the-internet.herokuapp.com/login"
VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"

# Browser/device capability matrix required by the task
CAPABILITIES = [
    {
        "bstack:options": {"os": "Windows", "osVersion": "11", "sessionName": "Login Test - Chrome"},
        "browserName": "Chrome",
        "browserVersion": "latest",
    },
    {
        "bstack:options": {"os": "Windows", "osVersion": "11", "sessionName": "Login Test - Firefox"},
        "browserName": "Firefox",
        "browserVersion": "latest",
    },
    {
        "bstack:options": {"os": "OS X", "osVersion": "Sonoma", "sessionName": "Login Test - Safari"},
        "browserName": "Safari",
        "browserVersion": "latest",
    },
    {
        "bstack:options": {"os": "Windows", "osVersion": "11", "sessionName": "Login Test - Edge"},
        "browserName": "Edge",
        "browserVersion": "latest",
    },
]


def run_login_test_on(capability):
    """Runs the login test against one BrowserStack capability and returns findings."""
    driver = webdriver.Remote(command_executor=BROWSERSTACK_URL, options=webdriver.ChromeOptions())
    # Merge in the BrowserStack capabilities via the w3c capabilities dict
    driver.capabilities.update(capability)

    findings = {"browser": capability["browserName"], "issues": []}
    try:
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 15)

        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password_field = driver.find_element(By.ID, "password")
        username_field.send_keys(VALID_USERNAME)
        password_field.send_keys(VALID_PASSWORD)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        flash = wait.until(EC.presence_of_element_located((By.ID, "flash")))
        if "You logged into a secure area" not in flash.text:
            findings["issues"].append("Login success message not found or incorrect text")
        if "/secure" not in driver.current_url:
            findings["issues"].append("Did not redirect to /secure page after login")

    except Exception as e:
        findings["issues"].append(f"Exception during test: {str(e)}")
    finally:
        driver.quit()

    return findings


@pytest.mark.parametrize("capability", CAPABILITIES, ids=[c["browserName"] for c in CAPABILITIES])
def test_login_cross_browser(capability):
    """Runs login test on each browser/device in the CAPABILITIES matrix."""
    result = run_login_test_on(capability)
    assert not result["issues"], f"Issues found on {result['browser']}: {result['issues']}"


if __name__ == "__main__":
    # Standalone run (outside pytest) that prints a findings report
    report = []
    for cap in CAPABILITIES:
        report.append(run_login_test_on(cap))

    print("\n=== Cross-Browser Test Report ===")
    for r in report:
        status = "PASS" if not r["issues"] else "FAIL"
        print(f"{r['browser']}: {status}")
        for issue in r["issues"]:
            print(f"   - {issue}")
