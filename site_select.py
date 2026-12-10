from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By

def site_select(wait):
    # Site select
    choose_shop_button = wait.until(ec.visibility_of_element_located((By.CLASS_NAME, "choose_shop")))
    choose_shop_button.click()
    shop_list_item = wait.until(ec.visibility_of_element_located((By.CLASS_NAME, "ShopViewer_row_btn")))
    shop_list_item.click()