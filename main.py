import argparse
import pyautogui
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from chrome_options import options
from login_flow import login_flow
from bay_selection import bay_selection
from place_on_monitor import place_on_monitor
from site_select import site_select
from dotenv import load_dotenv
import time
import os

# Define active bay
parser = argparse.ArgumentParser(description="Run the bay automation")
parser.add_argument("active_bay", type=int)
active_bay = parser.parse_args().active_bay

# Load env
load_dotenv(dotenv_path='.env')
email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

# Define driver and options
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)

def open_droptop():
    driver.get('https://droptop-app.com')
    login_flow(wait=wait, email=email, password=password)
    site_select(wait=wait)
    bay_selection(driver=driver, wait=wait, active_bay=active_bay)
    driver.minimize_window()
    place_on_monitor(driver=driver, active_bay=active_bay)
    driver.execute_script("document.body.style.zoom = '1.25'")
    pyautogui.hotkey('F11')

open_droptop()

time.sleep(2)