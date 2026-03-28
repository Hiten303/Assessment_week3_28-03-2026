from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
action = ActionChains(driver)


driver.get("https://www.vogue.in/")


driver.maximize_window()
shopping= driver.find_element(By.XPATH,'//a[text()="Shopping"]').click()

product=driver.find_element(By.XPATH,'(//span[@class="SpanWrapper-kFnjvc fvrhBe responsive-asset"]/child::picture/img)[2]')
action.scroll_to_element(product)
product.click()

window = driver.window_handles
driver.switch_to.window(window[-1])
sleep(2)
name = driver.find_element(By.XPATH,'//h1[@class="product-title title mb-0 h2"]')
price = driver.find_element(By.XPATH,'//span[@class="product-price-final product-price-final-sale"]/child::span[2]')
print(f'Name of Product= {name.text}, Price of Product = {price.text}')
sleep(2)
driver.quit()

driver.quit()