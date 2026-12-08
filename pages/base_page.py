from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from config.config import Config


#                                           == COMMON PAGE ACTIONS ==
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        # SauceDemo re-renders elements as pages change. Ignoring stale elements
        # lets a wait find the element again on its next poll instead of failing.
        self.wait = WebDriverWait(
            driver, Config.EXPLICIT_WAIT,
            ignored_exceptions=(StaleElementReferenceException,)
        )

    def open_url(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    #                                          == WAIT ACTIONS ==
    def wait_for_visibility(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_invisibility(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
            )

    def is_element_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        element.click()

    def type_text(self, locator, text):
        element = self.wait_for_visibility(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        try:
            return self.wait_for_visibility(locator).text
        except StaleElementReferenceException:
            # The page replaced the element after the wait found it; find it again.
            return self.wait_for_visibility(locator).text

    def has_text(self, locator, expected_text):
        """Return True once the element shows expected_text, or False when the wait ends.

        Every SauceDemo page uses the same .title element. Right after a click, the
        previous page's title is still on screen, so waiting for any visible title
        can read the old page. Waiting for the expected text avoids that.
        """
        try:
            return self.wait.until(
                lambda driver: driver.find_element(*locator).text == expected_text
            )
        except TimeoutException:
            return False

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def scroll_to_element(self, locator):
        element = self.wait_for_visibility(locator)
        ActionChains(self.driver).move_to_element(element).perform()


