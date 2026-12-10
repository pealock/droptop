from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
import os

def login_flow(wait, email, password):
    # Wait for email input to appear and fill with creds
    email_input = wait.until(ec.visibility_of_element_located((By.ID, "email")))
    email_input.send_keys(email)
    # Wait for continue button to appear and click, cool trendy thing to do
    continue_email_button = wait.until(ec.visibility_of_element_located((By.ID, "continueEmailBtn")))
    continue_email_button.click()
    # Wait for password and enter creds
    password_input = wait.until(ec.visibility_of_element_located((By.ID, "passwordInput")))
    password_input.send_keys(password)
    # Wait for login button and click
    login_button = wait.until(ec.visibility_of_element_located((By.ID, "loginBtn")))
    login_button.click()
