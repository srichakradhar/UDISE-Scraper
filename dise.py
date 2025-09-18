#!/usr/local/bin/python3
from selenium import webdriver
from time import sleep
import csv
import easyocr
from selenium.webdriver import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver import ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

grade = int(input("Class LKG(-1), UKG(0), 1-10: "))
grade = -1 if grade < 0 else grade % 10
# initialize an instance of the chrome driver (browser)
options = ChromeOptions()
# options.add_argument("--window-size=1920,1080")
# options.add_argument("--start-maximized")
# options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)
# visit UDISE website
driver.get('https://sdms.udiseplus.gov.in/p2/v1/login?state-id=128')
driver.maximize_window()
# scraping logic...
username = driver.find_element(By.ID, "username-field")
password = driver.find_element(By.ID, "password-field")
USER_NAME = "28204001807" if grade > 7 else "28204001805"
username.send_keys(USER_NAME)
password.send_keys("Adapur@1805")
password.send_keys(Keys.TAB)
captcha_image = driver.find_element(By.ID, "captchaImage")
captcha_image.screenshot('captcha.png')
reader = easyocr.Reader(['en'])
result = reader.readtext('captcha.png')
captcha = driver.find_element(By.ID, "captcha")
print("Solved Captcha:", result[0][1])
captcha.send_keys(result[0][1])
submit_button = driver.find_element(By.ID, "submit-btn")
sleep(5)
submit_button.click()

current_academic_year = WebDriverWait(driver, 10).until(
EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/app-main-routing/div[2]/div/div/div[1]/ul/li[1]")))
sleep(1)
current_academic_year.click()

close_button = WebDriverWait(driver, 10).until(
EC.element_to_be_clickable((By.XPATH, '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[2]/div/div/div[3]/button')))
sleep(1)
close_button.click()

lkg_b_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[2]/td[8]/a[2]'
ukg_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[3]/td[8]/a[2]'
class_1_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[4]/td[8]/a[2]'
class_2_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[5]/td[8]/a'
class_3_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[7]/td[8]/a'
class_4_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[8]/td[8]/a'
class_5_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[10]/td[8]/a'
class_6_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[12]/td[8]/a'
class_7_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[13]/td[8]/a'
class_8_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[1]/td[8]/a'
class_9_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[2]/td[8]/a'
class_10_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-school-dashboard-cy/div/div[1]/div/div/div/div/div/div/div[3]/table/tbody/tr[3]/td[8]/a'
classes = [lkg_b_xpath, ukg_xpath, class_1_xpath, class_2_xpath, class_3_xpath, class_4_xpath, class_5_xpath, class_6_xpath, class_7_xpath, class_8_xpath, class_9_xpath, class_10_xpath]
class_element = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, classes[grade + 1])))
sleep(2)
class_element.click()

sleep(6) # wait for student list to load
class_name = 'LKG' if grade == -1 else 'UKG' if grade == 0 else str(grade)
csvfile = open('students_' + class_name + '.csv', 'w', newline='')
fieldnames = ['name', 'dob', 'prev_school', 'admission_no', 'admission_date', 'address', 'mobile']
writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
writer.writeheader()
page = 0
while True:
    print("Target page:", page)
    for row in range(1, 11):
        # click next until we reach the target page
        for current_page in range(page):
            next_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="page-content-wrapper"]/main/div/div/div/app-student-tracking-cy/div[1]/div/div/div/div/div[2]/div/mat-paginator/div/div/div[2]/button[2]')))
            print(current_page + 1, end=", ")
            sleep(1)
            ActionChains(driver)\
                .scroll_to_element(next_button)\
                .perform()
            next_button.click()
            sleep(1)
        print()
        
        student_profile_xpath = '//*[@id="page-content-wrapper"]/main/div/div/div/app-student-tracking-cy/div[1]/div/div/div/div/div[2]/div/div[2]/table/tbody/tr[' + str(row) + ']/td[7]/a[4]'
        print('======== row: ', row, ' ========')
        try:
            student_profile_link = WebDriverWait(driver, 10).until(
EC.element_to_be_clickable((By.XPATH, student_profile_xpath)))
        except:
            print("No more students!")
            break
        sleep(1)
        student_profile_link.click()
        sleep(2)
        name = WebDriverWait(driver, 10).until(
EC.visibility_of_element_located((By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[1]/td/div/div/div[2]/div/table/tr[1]/td'))).get_attribute('innerText')
        date_of_birth = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[1]/td/div/div/div[2]/div/table/tr[3]/td').get_attribute('innerText')
        address = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[1]/td/div/div/div[2]/div/table/tr[10]/td').get_attribute('innerText')
        pincode = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[1]/td/div/div/div[2]/div/table/tr[11]/td').get_attribute('innerText')
        mobile = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[1]/td/div/div/div[2]/div/table/tr[12]/td').get_attribute('innerText')
        admission_no = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[2]/td/div/div/div[2]/div/table/tr[1]/td').get_attribute('innerText')
        admission_date = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[2]/td/div/div/div[2]/div/table/tr[2]/td').get_attribute('innerText')
        prev_school = driver.find_element(By.XPATH, '//*[@id="print-section"]/div[2]/table/tr[2]/td/div/div/div[2]/div/table/tr[6]/td').get_attribute('innerText')
        details = {
            'name': name,
            'dob': date_of_birth,
            'prev_school': prev_school,
            'admission_no': admission_no,
            'admission_date': admission_date,
            'address': address + ' ' + pincode,
            'mobile': mobile
        }
        print(details)
        writer.writerow(details)
        driver.back()
    next_button = WebDriverWait(driver, 10).until(
EC.visibility_of_element_located((By.XPATH, '//*[@id="page-content-wrapper"]/main/div/div/div/app-student-tracking-cy/div[1]/div/div/div/div/div[2]/div/mat-paginator/div/div/div[2]/button[2]')))
    sleep(3) # wait for attributes to load
    if next_button.get_attribute('disabled'):
        break
    page += 1

csvfile.close()
# release the resources allocated by Selenium and shut down the browser
driver.quit()
