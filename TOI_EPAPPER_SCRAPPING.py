from appium import webdriver
from selenium.webdriver.common.by import By
from appium.options.android import UiAutomator2Options
import os
import time

# Desired capabilities
options = UiAutomator2Options()
options.platform_name = 'Android'
options.platform_version = '14'  # Android version
options.device_name = 'RZ8T30LSY0J'  # Replace with your device name
options.app_package = 'com.toi.reader.activities'  # App package
options.app_activity = 'com.toi.reader.activities.DeeplinkSplashActivity'  # App activity
options.no_reset = True  # Prevent resetting app state

# Start Appium session
driver = webdriver.Remote(
    command_executor='http://localhost:4723',  # Ensure Appium server is running
    options=options
)

try:
    # Wait for the app to load
    print("Launching the app...")
    time.sleep(10)  # Adjust the wait time based on app load time

    # 1. Click on the "ePaper" Icon
    print("Clicking on the 'ePaper' icon...")
    epaper_icon_xpath = '(//android.widget.ImageView[@resource-id="com.toi.reader.activities:id/bottom_bar_icon"])[4]'  # Replace if needed
    driver.find_element(By.XPATH, epaper_icon_xpath).click()
    time.sleep(10)  # Wait for the ePaper section to load

    # 2. Navigate through the app and save images
    print("Navigating through the app and saving images...")

    # Create a folder to save images
    image_folder = "saved_images"
    if not os.path.exists(image_folder):
        os.makedirs(image_folder)

    # Find and save images
    image_index = 1
    for _ in range(5):  # Scroll through multiple pages, adjust the range if needed
        # Find all ImageView elements
        images = driver.find_elements(By.CLASS_NAME, "android.widget.ImageView")

        # Save images as screenshots
        for image in images:
            screenshot_path = os.path.join(image_folder, f"image_{image_index}.png")
            print(f"Saving image {image_index}...")
            driver.save_screenshot(screenshot_path)
            image_index += 1

        # Scroll to load the next set of images
        print("Scrolling down...")
        driver.swipe(500, 1500, 500, 500, 1000)  # Coordinates to swipe from bottom to top
        time.sleep(3)  # Wait for new content to load

    print("All images saved successfully!")

except Exception as e:
    print(f"An error occurred: {str(e)}")

finally:
    # Close the app and quit the session
    driver.quit()
    print("Session closed.")
