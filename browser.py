from screeninfo import get_monitors
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_monitor_for_bay(active_bay):
    monitors = sorted(get_monitors(), key=lambda m: m.x)
    return monitors[(active_bay - 1) % len(monitors)]


def create_driver(bay):
    monitor = get_monitor_for_bay(bay)

    options = Options()
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    }
    options.add_experimental_option("detach", True)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("prefs", prefs)
    options.add_argument(f"--window-position={monitor.x},{monitor.y}")
    options.add_argument("--kiosk")
    options.add_argument("--disable-features=LocalNetworkAccessChecks")

    return webdriver.Chrome(options=options)