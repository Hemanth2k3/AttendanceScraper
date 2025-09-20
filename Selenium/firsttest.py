from selenium import webdriver
import time

# Create ChromeOptions object
chrome_options = webdriver.ChromeOptions()

# Disable GPU acceleration, if needed (optional)
chrome_options.add_argument('--disable-gpu')

# Set the path to the ChromeDriver executable directly in ChromeOptions
chrome_options.binary_location = r"C:\Users\hp\Desktop\Selenium\chromedriver-win64\chromedriver.exe"

# Instantiate Chrome WebDriver with ChromeOptions
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://stats.espncricinfo.com/ci/engine/player/34102.html?class=2;template=results;type=batting;view=series")

# Add a delay to ensure the page is loaded (you may use WebDriverWait for more robust waiting)
time.sleep(5)

# Locate the input fields by name and send keys
username_input = driver.find_element("name", "username")  # Assuming the name is "txtUsername" (update if needed)
username_input.send_keys("admin")

password_input = driver.find_element("name", "password")  # Assuming the name is "txtPassword" (update if needed)
password_input.send_keys("admin123")

# Locate the "Login" button by class name and click it
login_button = driver.find_element("class name", "orangehrm-login-button")
login_button.click()

# Add another delay for observation (you can interact with the page as needed)
time.sleep(10)

# The browser window will stay open until you manually close it
