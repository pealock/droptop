from screeninfo import get_monitors

def place_on_monitor(driver, active_bay):
    monitors = sorted(get_monitors(), key=lambda m: m.x)   # left to right
    monitor = monitors[(active_bay - 1) % len(monitors)]           # bay 1 → left, bay 2 → right
    driver.set_window_position(monitor.x, monitor.y)
    driver.maximize_window()