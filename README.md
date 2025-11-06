# 🧪 QA Automation Assignment – SauceDemo Website

This repository contains an automated UI testing suite for [SauceDemo](https://www.saucedemo.com/) built using **Python**, **Pytest**, and **Selenium WebDriver**.
It demonstrates automated functional testing for login and cart features, following clean automation practices.

---

## 📁 Project Structure

```
Angara_Automation_Project/
│
├── conftest.py             # Pytest fixture for browser setup and teardown
├── test_saucedemo.py       # Test class containing 3 automated test cases
├── requirements.txt        # Required Python packages
└── README.md               # Project documentation
```

---

## ⚙️ 1. Prerequisites

Ensure you have the following installed:

* **Python** ≥ 3.8
* **Google Chrome** (latest stable version)
* **pip** (Python package manager)

Verify versions:

```bash
python --version
pip --version
chrome --version
```

---

## 📦 2. Project Setup

Clone or copy this project, then install dependencies:

```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, install manually:

```bash
pip install selenium pytest webdriver-manager
```

---

## 🌐 3. About the Framework

This automation framework is built using:

* **Selenium WebDriver** → For UI interactions
* **WebDriver Manager** → Auto-manages ChromeDriver
* **Pytest** → Lightweight test execution framework
* **Python Fixtures** → For reusable setup/teardown logic

---

## 🧩 4. Browser Configuration (conftest.py)

The fixture launches a **clean Chrome session per test** to avoid session conflicts and block pop-ups.


## 🧠 5. Test Implementation (test_saucedemo.py)


## 🧪 6. Running the Tests

To run all tests:

```bash
pytest -v
```

To run a specific test:

```bash
pytest -v -k "test_add_to_cart"
```

To generate a simple HTML report:

```bash
pytest -v --html=report.html
```

---

## ✅ 7. Expected Test Cases

| Test Case         | Description                                     | Expected Result                                          |
| ----------------- | ----------------------------------------------- | -------------------------------------------------------- |
| **Login Success** | Log in with valid credentials (`standard_user`) | Navigates to the inventory page                          |
| **Login Failure** | Log in with `locked_out_user`                   | Displays “Sorry, this user has been locked out.” message |
| **Add to Cart**   | Add “Sauce Labs Backpack” to cart               | Cart badge updates to show count `1`                     |

---

## 🧹 8. Common Troubleshooting

| Issue                                | Cause                           | Fix                                       |
| ------------------------------------ | ------------------------------- | ----------------------------------------- |
| ChromeDriver mismatch                | Browser version updated         | Delete cache: `~/.wdm/drivers` and rerun  |
| Password manager popup               | Chrome credentials not disabled | Ensure `prefs` are set in fixture         |
| One test fails when all run together | Shared browser state            | Use `scope="function"` fixture (as above) |

---

## 🏁 9. Key Learnings

* Proper fixture scoping ensures test independence
* Using `webdriver_manager` eliminates manual driver management
* Explicit waits (`WebDriverWait`) stabilize test execution
* Chrome preferences and flags can prevent unwanted pop-ups

---

## 👨‍💻 Author

**AJAY SHRIVAS**
Role: QA Automation Engineer
Assignment: *QA Automation Developer (SauceDemo)*

---
