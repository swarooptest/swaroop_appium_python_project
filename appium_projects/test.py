from appium import webdriver
from selenium.webdriver.common.by import By  # Import By from selenium
from appium.options.android import UiAutomator2Options

# Define desired capabilities
options = UiAutomator2Options()
options.platform_name = 'Android'
options.platform_version = '10.0'  # Use the correct Android version
options.device_name = '52000a8bca9656f1'  # Adjust to your device or emulator
options.app_package = 'com.sec.android.app.popupcalculator'  # Your app's package name
options.app_activity = 'com.sec.android.app.popupcalculator.Calculator'  # The main activity of your app
options.no_reset = True  # Optionally, prevent resetting the app state

# Set up the WebDriver
driver = webdriver.Remote(
    command_executor='http://localhost:4723',  # Make sure the server is running at this address
    options=options
)

# Click on "2"
driver.find_element(By.ID, "com.sec.android.app.popupcalculator:id/calc_keypad_btn_05").click()

# Click on "+"
driver.find_element(By.ID, "com.sec.android.app.popupcalculator:id/calc_keypad_btn_add").click()

# Click on "5"
driver.find_element(By.ID, "com.sec.android.app.popupcalculator:id/calc_keypad_btn_05").click()

# Click on "="
driver.find_element(By.ID, "com.sec.android.app.popupcalculator:id/calc_keypad_btn_equal").click()

# Take a screenshot
driver.save_screenshot('screenshot.png')

# Close the app
driver.close_app()

# Quit the session
driver.quit()
