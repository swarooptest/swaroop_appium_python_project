from appium import webdriver
from selenium.webdriver.common.by import By
from appium.options.android import UiAutomator2Options
import os
import time

# Desired capabilities
options = UiAutomator2Options()
options.platform_name = 'Android'
options.platform_version = '9'  # Android version
options.device_name = '988ed4384931475637'  # Replace with your device name
options.app_package = 'com.toi.reader.activities'  # App package
options.app_activity = 'com.toi.reader.activities.DeeplinkSplashActivity'  # App activity
options.no_reset = True  # Prevent resetting app state

# Start Appium session
driver = webdriver.Remote(
    command_executor='http://localhost:4723',  # Ensure Appium server is running
    options=options
)

try:
    # Step 1: Launch the app and wait for it to load
    print("Launching the app...")
    time.sleep(40)  # Wait for the app to load

    # Step 2: Click on the "ePaper" icon and wait for the page to load
    print("Clicking on the 'ePaper' icon...")
    epaper_icon_xpath = '(//android.widget.ImageView[@resource-id="com.toi.reader.activities:id/bottom_bar_icon"])[4]'
    driver.find_element(By.XPATH, epaper_icon_xpath).click()
    time.sleep(20)  # Wait for the ePaper section to load

    # Step 3: Prepare folders for saving images and links
    print("Preparing folders to save images and links...")
    image_folder = "saved_images"
    link_file = "saved_links.txt"
    if not os.path.exists(image_folder):
        os.makedirs(image_folder)

    # Initialize the file to save image information
    with open(link_file, 'w') as f:
        f.write("Image Details:\n")

    # Step 4: Function to save page content and log image attributes
    def save_page_content(image_index):
        print(f"Capturing content for page {image_index}...")

        # Find all images on the current screen
        images = driver.find_elements(By.CLASS_NAME, "android.widget.ImageView")

        # Save screenshot of the page
        screenshot_path = os.path.join(image_folder, f"page_{image_index}.png")
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved: {screenshot_path}")

        # Log available attributes of images
        with open(link_file, 'a') as f:
            for idx, image in enumerate(images):
                resource_id = image.get_attribute("resource-id")
                content_desc = image.get_attribute("content-desc")
                bounds = image.get_attribute("bounds")

                f.write(f"Page {image_index} - Image {idx+1}:\n")
                f.write(f"  Resource ID: {resource_id}\n")
                f.write(f"  Content Desc: {content_desc}\n")
                f.write(f"  Bounds: {bounds}\n\n")
                print(f"Logged Image {idx+1} details on Page {image_index}")

    # Step 5: Start capturing content and navigating pages
    page_index = 1
    next_icon_xpath = '//android.view.View[@resource-id="mobNextPage"]/android.widget.Image'

    while True:
        # Save content of the current page
        save_page_content(page_index)

        # Check if the "Next" (>) icon is present
        next_icon = driver.find_elements(By.XPATH, next_icon_xpath)
        if next_icon:
            print("Next icon found, navigating to the next page...")
            next_icon[0].click()  # Click on the "Next" icon
            time.sleep(10)  # Wait for the next page to load
            page_index += 1
        else:
            print("No 'Next' icon found. Reached the last page.")
            break

    print("All pages captured successfully!")

except Exception as e:
    print(f"An error occurred: {str(e)}")

finally:
    # Step 6: Close the app and quit the session
    driver.quit()
    print("Session closed.")
