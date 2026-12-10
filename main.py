import argparse
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from chrome_options import options
from login_flow import login_flow
from bay_selection import bay_selection
from site_select import site_select
from dotenv import load_dotenv
import time
import os

# Load env
load_dotenv(dotenv_path='.env')
email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")
bay = os.getenv("BAY")


# Define driver and options
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 60)

# Define active bay
parser = argparse.ArgumentParser(description="Run the bay automation")
parser.add_argument("active_bay", type=int)
active_bay = parser.parse_args().active_bay

def open_droptop():
    driver.get('https://droptop-app.com')
    login_flow(wait=wait, email=email, password=password)
    site_select(wait=wait)
    bay_selection(driver=driver, wait=wait, active_bay=active_bay)
    driver.execute_script("document.body.style.zoom = '1.25'")

open_droptop()

time.sleep(2)