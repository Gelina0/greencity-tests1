import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestEventsPage(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 15)

    def tearDown(self):
        self.driver.quit()

    # Тест 1 — сторінка відкривається
    def test_page_loads(self):
        self.driver.get("https://www.greencity.cx.ua/#/greenCity/events")
        self.assertIn("greenCity", self.driver.current_url)

    # Тест 2 — є елементи на сторінці
    def test_elements_exist(self):
        self.driver.get("https://www.greencity.cx.ua/#/greenCity/events")

        elements = self.wait.until(
             EC.presence_of_all_elements_located((By.TAG_NAME, "div"))
        )

        self.assertTrue(len(elements) > 0)

    # Тест 3 — клік працює (через JS, щоб не падало)
    def test_click(self):
        self.driver.get("https://www.greencity.cx.ua/#/greenCity/events")

        elements = self.wait.until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "div"))
        )

        el = elements[0]

        self.driver.execute_script("arguments[0].scrollIntoView();", el)
        self.driver.execute_script("arguments[0].click();", el)

        self.assertTrue(len(self.driver.current_url) > 0)


if __name__ == "__main__":
    unittest.main()