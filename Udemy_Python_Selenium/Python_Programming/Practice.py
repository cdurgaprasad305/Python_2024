import os
def headless_chrome():
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    service = Service(ChromeDriverManager().install())
    ops = webdriver.ChromeOptions()
    ops.add_argument("--headless")  # Headless mode
    ops.add_argument("--disable-gpu")  # (Optional) For Windows compatibility
    driver = webdriver.Chrome(service=service, options=ops)
    
    # Get ChromeDriver version
    driver_version = driver.capabilities.get('chrome', {}).get('chromedriverVersion')
    print("ChromeDriver version:", driver_version)
    # Fallback: Some versions use a different key
    return driver

driver = headless_chrome()
driver.get("https://google.com/")
print(driver.title)

driver.save_screenshot(os.getcwd() + "\\homepage.png")
print(driver.current_url)
driver.quit()

import openpyxl

# EXcel file location 
#excel_path = "E:/Python_2024_12/Udemy/Selenium_WebDriver/ClassExamples7/ClassExamples/data.xlsx"
#excel_path = "E:\\Python_2024_12\\Udemy\\Selenium_WebDriver\\ClassExamples7\\ClassExamples\\data.xlsx"
excel_path = r"E:\Python_2024_12\Udemy\Selenium_WebDriver\ClassExamples7\ClassExamples\data.xlsx"

wb = openpyxl.load_workbook(excel_path)
sh = wb["Sheet1"]
row = sh.max_row
col = sh.max_column

print("Max Row:",row)
print("Max Col:",col)

print(type(row))
print(type(col))

for r in range(1,7):
    print()
    for c in range(1, 5):
        print(sh.cell(r, c).value, end="\t\t")
#     print()


