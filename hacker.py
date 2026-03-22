from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

# Setup
driver = webdriver.Chrome()
driver.get("https://www.hackerrank.com/auth/login")

# LOGIN manually
input("Login and press Enter here...")

# Go to submissions
driver.get("https://www.hackerrank.com/dashboard")

time.sleep(5)

# Create folder
os.makedirs("hackerrank_solutions", exist_ok=True)

# NOTE: HackerRank UI changes often → selectors may need tweak
problems = driver.find_elements(By.CSS_SELECTOR, "a.challenge-list-item")

for i, prob in enumerate(problems):
    try:
        title = prob.text.replace(" ", "_")
        prob.click()
        time.sleep(3)

        code = driver.find_element(By.CLASS_NAME, "view-lines").text

        with open(f"hackerrank_solutions/{title}.txt", "w") as f:
            f.write(code)

        driver.back()
        time.sleep(2)

    except Exception as e:
        print("Error:", e)

driver.quit()