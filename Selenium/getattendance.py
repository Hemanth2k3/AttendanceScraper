from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Create ChromeOptions object
chrome_options = webdriver.ChromeOptions()

# Disable GPU acceleration, if needed (optional)
chrome_options.add_argument('--disable-gpu')

# Set the path to the ChromeDriver executa xvble directly in ChromeOptions
chrome_options.binary_location = r"C:\Users\hp\Desktop\Selenium\chromedriver-win64\chromedriver.exe"

# Instantiate Chrome WebDriver with ChromeOptions
# x=input("ENter your last 3 digits ")
y="160120733105P"
time.sleep(2)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://erp.cbit.org.in/Login.aspx?ReturnUrl=%2fbeeserp%2flogin.aspx")

username_element = driver.find_element(By.XPATH, '//*[@id="txtUserName"]')

# Send keys to the input field
username_element.send_keys(y)

next_button = driver.find_element(By.XPATH, '//*[@id="btnNext"]')

# Click the "Next" button
next_button.click()
time.sleep(2)

password_element = driver.find_element(By.XPATH, '//*[@id="txtPassword"]')

# Send keys to the password input field
password_element.send_keys(y)

submit_button = driver.find_element(By.XPATH, '//*[@id="btnSubmit"]')
submit_button.click()
# Click the "Submit" button
time.sleep(5)

link_element = driver.find_element(By.ID, "ctl00_cpStud_lnkStudentMain")

# Click the link
link_element.click()

time.sleep(10)
span_element = driver.find_element(By.ID, "ctl00_cpStud_lblTotalPercentage")

# Get the text content of the span element
percentage_text = span_element.text

# Print or use the extracted text
print("Percentage:", percentage_text)

# submit_button.click()
driver.quit()
