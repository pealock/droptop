from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By
import time

def bay_selection(driver, wait, active_bay):
    # Pull bay order page fullscreen
    driver.get("https://droptop-app.com/dash/active_orders?t=fullscreen")

    # Bay Selection flow
    bay_select_window = wait.until(ec.element_to_be_clickable(("xpath", "//*[@title='Bay Display']")))
    bay_select_window.click()

    # Define bay xpath dictionary
    bay_xpaths = {
        1: "//span[contains(text(), 'Bay 1')]",
        2: "//span[contains(text(), 'Bay 2')]",
        3: "//span[contains(text(), 'Bay 3')]",
        4: "//span[contains(text(), 'Bay 4')]"
    }

    # Deselect all bays but active
    if 1 <= active_bay <= 4:
        for bay_num, xpath in bay_xpaths.items():
            if bay_num != active_bay:
                bay_deselect = wait.until(ec.element_to_be_clickable(("xpath", xpath)))
                bay_deselect.click()

    bay_select_confirm = wait.until(ec.element_to_be_clickable(("xpath", "//*[contains(text(), 'Save')]")))
    bay_select_confirm.click()

    # Digital signage loop, hardcoded loop time for now
    if active_bay == 5:
        droptop_window = driver.current_window_handle
        time.sleep(20)
        # After 30 seconds, enter while loop
        while True:
            driver.switch_to.new_window("tab")
            driver.get("https://oilstopindustries.com/videos/waiting_room.mp4")
            # Manually play video
            # driver.execute_script("document.querySelector('video').play();")
            signage_window = driver.current_window_handle
            time.sleep(337)
            driver.close()
            driver.switch_to.window(droptop_window)
            time.sleep(20)