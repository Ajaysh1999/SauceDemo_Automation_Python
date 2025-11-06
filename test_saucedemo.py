import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.usefixtures("setup")
class TestSauceDemo:

    def login(self, username, password):
        """Reusable login function."""
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        ).send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    def test_login_success(self):
        """Verify login success for standard_user."""
        self.driver.get("https://www.saucedemo.com/")
        self.login("standard_user", "secret_sauce")

        # Wait for inventory page to load
        inventory_page = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_list"))
        )
        assert inventory_page.is_displayed(), "Inventory page not visible after login"

    def test_login_failure(self):
        """Verify error message for locked out user."""
        self.driver.get("https://www.saucedemo.com/")
        self.login("locked_out_user", "secret_sauce")

        # Wait for error message to appear
        error_message = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h3[contains(@data-test, 'error')]")
            )
        )
        msg_text = error_message.text.strip()
        print(f"Captured error message: {msg_text}")
        assert "locked out" in msg_text.lower(), f"Unexpected error: {msg_text}"


    def test_add_to_cart(self):
        """Verify adding 'Sauce Labs Backpack' updates cart count."""
        self.driver.get("https://www.saucedemo.com/")
        self.login("standard_user", "secret_sauce")

        # Wait for inventory page to load completely
        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_container"))
        )

        # Click 'Add to cart' button for Sauce Labs Backpack
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

        # Verify cart badge shows 1 item
        cart_badge = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
        )

        assert cart_badge.text == "1", "Cart count should be 1 after adding a product"

