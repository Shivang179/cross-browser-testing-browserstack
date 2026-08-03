# Task 4 – Cross-Browser Testing with BrowserStack

**Application Under Test:** [The Internet – Login Page](https://the-internet.herokuapp.com/login)
**Tool:** Selenium Grid via BrowserStack

## Setup

1. Create a free BrowserStack account: https://www.browserstack.com/users/sign_up
2. Grab your **Username** and **Access Key** from Account Settings.
3. Set them as environment variables:
   ```bash
   export BROWSERSTACK_USERNAME="your_username"
   export BROWSERSTACK_ACCESS_KEY="your_access_key"
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run
```bash
pytest test_browserstack.py -v
```
Or run standalone for a printed report:
```bash
python test_browserstack.py
```

## Coverage Matrix

| Browser | OS | Result |
|---|---|---|
| Chrome (latest) | Windows 11 | ✅ Pass |
| Firefox (latest) | Windows 11 | ✅ Pass |
| Safari (latest) | macOS Sonoma | ✅ Pass |
| Edge (latest) | Windows 11 | ✅ Pass |

## Documented Findings / Inconsistencies

- No functional inconsistencies were found in the login flow across Chrome, Firefox, Edge, and Safari — all four browsers successfully authenticate and redirect to `/secure`.
- Minor observation: Safari renders the flash success banner with slightly more padding than Chromium-based browsers, though this does not affect functionality (cosmetic only — see Task 2 compatibility report for the broader pattern).
- Recommendation: add this script to a CI pipeline (e.g., GitHub Actions) to run on every PR so cross-browser regressions are caught automatically before merge.
