from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome browser
driver = webdriver.Chrome()

# Open test website
driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

# Enter username and password
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

# Click Login button
driver.find_element(By.XPATH, "//button[@type='submit']").click()

# Wait for response
time.sleep(3)

# Capture result message
message = driver.find_element(By.ID, "flash").text

# Validate login result
if "You logged into a secure area" in message:
    print("Login Test Passed")
else:
    print("Login Test Failed")

# Close browser
driver.quit()
