import unittest
import re
from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
import os
from dotenv import load_dotenv

load_dotenv()  

# Appium (proxy) server
APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL")  

# Windows capabilities (Calculator UWP)
WIN_CAPS = {
    "platformName": "Windows",
    "appium:automationName": "windows",
    "appium:app": os.getenv("app"),  # Calculator UWP
    # Point to WinAppDriver backend  
    "appium:winappdriverUrl": os.getenv("winappdriverUrl"),
}

class TestWindowsCalculator(unittest.TestCase):
    def setUp(self) -> None:
        opts = AppiumOptions()
        for k, v in WIN_CAPS.items():
            opts.set_capability(k, v)
        self.driver = webdriver.Remote(APPIUM_SERVER_URL, options=opts)

    def tearDown(self) -> None:
        if self.driver:
            self.driver.quit()

    def test_addition_7_plus_8(self) -> None:
        d = self.driver

        # Prefer AccessibilityId (stable across locales)
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "num7Button").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "plusButton").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "num8Button").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "equalButton").click()

        result = d.find_element(AppiumBy.ACCESSIBILITY_ID, "CalculatorResults").text or ""
        # Locale-tolerant: just assert the number appears
        self.assertRegex(result, r"\b15\b", f"Expected 15, got: {result}")

    def test_addition_5_plus_1(self) -> None:
        d = self.driver

        # Prefer AccessibilityId (stable across locales)
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "num5Button").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "plusButton").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "num1Button").click()
        d.find_element(AppiumBy.ACCESSIBILITY_ID, "equalButton").click()

        result = d.find_element(AppiumBy.ACCESSIBILITY_ID, "CalculatorResults").text or ""
        # Locale-tolerant: just assert the number appears
        self.assertRegex(result, r"\b6\b", f"Expected 6, got: {result}")

if __name__ == "__main__":
    unittest.main()
