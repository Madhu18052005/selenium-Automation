import time

from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

sortable_xpath = "//div[normalize-space()='Shopping']//span[@class='ui-icon ui-icon-minusthick portlet-toggle']"
Drag_and_drop_xpath = "//span[@class='link_span'][normalize-space()='Drag And Drop']"
Drag_xpath = "//img[@alt='On top of Kozi kopka']"
Drop_xpath = "//div[@id='trash']"
select_element_xpath = "//span[@class='link_span'][normalize-space()='Select Elements']"
items_xpath = "//html/body/ol/li"
item1_xpath = "//li[normalize-space()='Item 1']"
item5_xpath = "//li[normalize-space()='Item 5']"
Draggable_box_xpath = "//span[@class='link_span'][normalize-space()='Draggable Boxes']"
Drag_element_xpath = "//div[@id='draggable']"
Drop_element_xpath = "//body"
dropdown_xpath = "//span[@class='link_span'][normalize-space()='DropDown Menu']"
dropdown_menu_xpath = "//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//p//select"
tester_hub_xpath = "//a[@class='no_border'][contains(text(),'Tester’s Hub')]//span"
demo_testing_side_xpath = "//span[normalize-space()='Demo Testing Site']//span"
tooltip_xpath = "//span[normalize-space()='Tooltip']"
tower_xpath = "//img[@alt='Tower Bridge']"
date_picker_xpath = "//*[@id='menu-item-2827']/a/span"
Date_xpath = "//input[@id='datepicker']"
Table_xpath = "//div[@id='ui-datepicker-div']"
year_xpath = "//span[@class='ui-datepicker-year']"
month_xpath = "//span[@class='ui-datepicker-month']"
left_next_xpath = "//span[@class='ui-icon ui-icon-circle-triangle-w']"
dates_xpath = "//table/tbody/tr/td"
Dialog_box_xpath = "//*[@id='menu-item-2828']/a/span"
create_new_user_xpath = "//button[@id='create-user']"
name_xpath = "//input[@id='name']"
email_xpath = "//input[@id='email']"
password_xpath = "//input[@id='password']"
create_account_xpath = "//button[normalize-space()='Create an account']"
progress_box_xpath = "//*[@id='menu-item-2832']/a/span"
start_download_xpath = "//button[@id='downloadButton']"
auto_completed = "//*[@id='menu-item-2833']/a/span"
search_xpath = "//*[@id='search']"
suggestion_xpath = "//*[@id='ui-id-1']"
accordion_and_tab_xpath = "//*[@id='menu-item-2835']/a/span"
section_1 ="//*[@id='ui-id-1']"
section_4 = "//*[@id='ui-id-7']"
frames_and_tab_xpath = "//a[@class='last_submenu_item']//span[contains(text(),'Frames And Windows')]"
click_here_xpath = "//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//a[@class='button e.g. button_hilite button_pale small_button'][normalize-space()='Click Here']"
angular_practice_xpath  = "//span[normalize-space()='AngularJS Protractor Practice Site']"
filters_xpath = "//span[normalize-space()='AngularJS Protractor Practice Site']"
search_filter_xpath = "//a[normalize-space()='SearchFilter']"
payee_name_xpath = "//*[@id='input1']"
all_account_xpath = "//*[@id='input2']"
multiform_xpath = "//span[normalize-space()='Multiform']"
name_multiform_xpath = "//input[@name='name']"
email_multiform_xpath = "//input[@name='email']"
Next_section_xpath = "//a[normalize-space()='Next Section']"
console_of_choice_xpath  = "//*[@id='form-views']/div[1]/div[1]/label/input"
Next_section2_xpath = "//span[@class='glyphicon glyphicon-circle-arrow-right']"
Submit_xpath = "//button[normalize-space()='Submit']"
Banking_project_xpath = "//span[normalize-space()='Banking Project']"
customer_login_xpath = "//button[normalize-space()='Customer Login']"
your_name_xpath = "//select[@id='userSelect']"
login_banking_xpath = "//button[normalize-space()='Login']"
Deposit_xpath = "/html/body/div/div/div[2]/div/div[3]/button[2]"
amount_to_deposit_xpath = "/html/body/div/div/div[2]/div/div[4]/div/form/div/input"
money_deposit_xpath = "/html/body/div/div/div[2]/div/div[4]/div/form/button"
scrollable_xpath = "//span[normalize-space()='Scrollable']"
webtable_xpath = "//span[normalize-space()='WebTable']"
single_web_value_xpath = "//table[@class='table table-striped']/tbody/tr[1]/td[3]"
first_row_xpath = "//table[@class='table table-striped']/tbody/tr[2]"
rows_webtable_xpath = "//table[@class='table table-striped']/tbody/tr"


driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://www.globalsqa.com/demo-site/sorting/')
driver.implicitly_wait(3)
print(driver.title)
iframe = driver.find_element(By.XPATH,"//*[@id='post-2675']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,sortable_xpath).click()
time.sleep(3)
driver.switch_to.default_content()

driver.find_element(By.XPATH,Drag_and_drop_xpath).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2669']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
photo = driver.find_element(By.XPATH,Drag_xpath)
photo_drop = driver.find_element(By.XPATH,Drop_xpath)
actions = ActionChains(driver)
actions.drag_and_drop(photo,photo_drop).perform()
time.sleep(15)
driver.switch_to.default_content()

driver.find_element(By.XPATH,select_element_xpath).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2649']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
time.sleep(7)
driver.find_elements(By.XPATH,items_xpath)
element1 = driver.find_element(By.XPATH,item1_xpath)
actions = ActionChains(driver)
actions.double_click(element1).pause(0.5).perform()
time.sleep(3)
element5 = driver.find_element(By.XPATH,item5_xpath)
actions = ActionChains(driver)
actions.drag_and_drop(element1,element5).perform()
time.sleep(3)
driver.switch_to.default_content()

driver.find_element(By.XPATH,Draggable_box_xpath).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2665']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
drag_element = driver.find_element(By.XPATH,Drag_element_xpath)
drop_element = driver.find_element(By.XPATH,Drop_element_xpath)
actions = ActionChains(driver)
actions.drag_and_drop(drag_element,drop_element).perform()
time.sleep(3)
driver.switch_to.default_content()

driver.find_element(By.XPATH,dropdown_xpath).click()
drop_down = Select(driver.find_element(By.XPATH,dropdown_menu_xpath))
drop_down.select_by_visible_text("India")
time.sleep(6)

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,tooltip_xpath).click()
time.sleep(3)
iframe = driver.find_element(By.XPATH,"//*[@id='post-2679']/div[2]/div/div/div[1]/p[1]/iframe")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,tower_xpath).click()
time.sleep(8)
driver.switch_to.default_content()

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,date_picker_xpath).click()
time.sleep(7)
iframe = driver.find_element(By.XPATH,"//*[@id='post-2661']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,Date_xpath).click()
time.sleep(3)
excepted_date = "18"
excepted_month = "May"
excepted_year = "2024"

while True:
    month = driver.find_element(By.XPATH,month_xpath).text
    year = driver.find_element(By.XPATH,year_xpath).text
    if month == excepted_month and year == excepted_year:
        break
    else:
        driver.find_element(By.XPATH,left_next_xpath).click()
all_days = driver.find_elements(By.XPATH,dates_xpath)
for i in all_days :
    if i.text == excepted_date:
        i.click()
time.sleep(3)
driver.switch_to.default_content()

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,Dialog_box_xpath).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2663']/div[2]/div/div/div[1]/p[1]/iframe")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,create_new_user_xpath).click()
name_field = (driver.find_element(By.XPATH,name_xpath))
name_field.clear()
name_field.send_keys("madhumitha")
email_field = driver.find_element(By.XPATH,email_xpath)
email_field.clear()
email_field.send_keys("madhu_tester@gmail.com")
password_field = driver.find_element(By.XPATH,password_xpath)
password_field.clear()
password_field.send_keys("madhu30000")
driver.find_element(By.XPATH,create_account_xpath).click()
time.sleep(10)
driver.switch_to.default_content()

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,progress_box_xpath).click()
iframe = driver.find_element(By.XPATH,"//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//iframe[@class='demo-frame']")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,start_download_xpath).click()
time.sleep(5)
driver.switch_to.default_content()

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,auto_completed).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2656']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
search_auto = driver.find_element(By.XPATH,search_xpath)
search_auto.send_keys("a")
wait = WebDriverWait(driver, 10)
suggestions = wait.until(EC.presence_of_all_elements_located((By.XPATH,suggestion_xpath)))
time.sleep(5)
for suggestion in suggestions:
    if "annttop C13" in suggestion.text:
        suggestion.click()
        break
time.sleep(3)

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,accordion_and_tab_xpath).click()
iframe = driver.find_element(By.XPATH,"//*[@id='post-2654']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(iframe)
driver.find_element(By.XPATH,section_1).click()
driver.find_element(By.XPATH,section_4).click()
time.sleep(3)

tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
demotesting = driver.find_element(By.XPATH,demo_testing_side_xpath)
actions = ActionChains(driver)
actions.move_to_element(demotesting).perform()
time.sleep(3)
driver.find_element(By.XPATH,frames_and_tab_xpath).click()
driver.find_element(By.XPATH,click_here_xpath).click()
time.sleep(3)
all_win = driver.window_handles
for a in all_win:
    driver.switch_to.window(a)
    print(driver.title)
time.sleep(3)

driver.back()
tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
time.sleep(3)
practice_site = driver.find_element(By.XPATH,angular_practice_xpath)
actions = ActionChains(driver)
actions.move_to_element(practice_site).perform()
driver.find_element(By.XPATH,filters_xpath).click()
driver.find_element(By.XPATH,search_filter_xpath).click()
driver.find_element(By.XPATH,payee_name_xpath).send_keys("Bill")
account = driver.find_element(By.XPATH,all_account_xpath)
dropdown = Select(account)
dropdown.select_by_visible_text("Bank Savings")
time.sleep(3)

driver.back()
tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
practice_site = driver.find_element(By.XPATH,angular_practice_xpath)
actions = ActionChains(driver)
actions.move_to_element(practice_site).perform()
driver.find_element(By.XPATH,multiform_xpath).click()
driver.find_element(By.XPATH,name_multiform_xpath).send_keys("monica")
driver.find_element(By.XPATH,email_multiform_xpath).send_keys("monica.coolie@gmail.com")
driver.find_element(By.XPATH,Next_section_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,console_of_choice_xpath).click()
driver.find_element(By.XPATH,Next_section2_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,Submit_xpath).click()
Alert(driver).accept()
time.sleep(5)

driver.back()
driver.back()
driver.back()
wait = WebDriverWait(driver, 10)
tester_hub = wait.until(EC.presence_of_element_located((By.XPATH, tester_hub_xpath)))
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
practice_site = driver.find_element(By.XPATH,angular_practice_xpath)
actions = ActionChains(driver)
actions.move_to_element(practice_site).perform()
time.sleep(3)
driver.find_element(By.XPATH,scrollable_xpath).click()
time.sleep(3)
driver.execute_script("window.scrollBy(0,500)")
time.sleep(3)

driver.back()
tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
practice_site = driver.find_element(By.XPATH,angular_practice_xpath)
actions = ActionChains(driver)
actions.move_to_element(practice_site).perform()
time.sleep(3)
driver.find_element(By.XPATH,webtable_xpath).click()
time.sleep(3)
first_value = driver.find_element(By.XPATH,single_web_value_xpath).text
print(first_value)
time.sleep(3)
first_row = driver.find_element(By.XPATH,first_row_xpath).text
print(first_row)
time.sleep(3)
rows = len(driver.find_elements(By.XPATH,rows_webtable_xpath))
print(rows)
time.sleep(3)

driver.back()
tester_hub = driver.find_element(By.XPATH,tester_hub_xpath)
actions = ActionChains(driver)
actions.move_to_element(tester_hub).perform()
practice_site = driver.find_element(By.XPATH,angular_practice_xpath)
actions = ActionChains(driver)
actions.move_to_element(practice_site).perform()
time.sleep(3)
driver.find_element(By.XPATH,Banking_project_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,customer_login_xpath).click()
time.sleep(3)
name = driver.find_element(By.XPATH,your_name_xpath)
dropdown = Select(name)
dropdown.select_by_visible_text("Harry Potter")
driver.find_element(By.XPATH,login_banking_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,Deposit_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,amount_to_deposit_xpath).send_keys("100000")
driver.find_element(By.XPATH,money_deposit_xpath).click()
time.sleep(3)
driver.find_element(By.XPATH,value="//button[normalize-space()='Logout']").click()
time.sleep(3)
driver.find_element(By.XPATH,value="//button[normalize-space()='Home']").click()
time.sleep(3)
driver.quit()