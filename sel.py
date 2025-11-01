import time
import random
from selenium import webdriver # main module which will control the browser.
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By # to find the elements by its id.
from selenium.webdriver.common.keys import Keys # gives access to the keyboard.
from webdriver_manager.chrome import ChromeDriverManager 
from bs4 import BeautifulSoup
import urllib.parse

\
from notify import notifyMeError,notifyMeStatus
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




def getLinksFromGoogleDotCom(searchQuery,driver):
    googleUrl="https://www.google.com/"
    driver.get(googleUrl)
    searchBox=driver.find_element(By.NAME,'q')
    for c in searchQuery:
        time.sleep(random.randint(1,5)*1.0/10)
        searchBox.send_keys(c) # this lines will simulate the keyboard typing.

    searchBox.send_keys(Keys.ENTER) # to simulate the enter keypress.
    time.sleep(2)
    reCaptchaSolved=False
    while not reCaptchaSolved:
        currentUrl=driver.current_url
        # print(currentUrl,type(currentUrl)) # to debug the captcha page
        if 'sorry' in currentUrl :
            notifyMeStatus("reCaptcha",reCaptchaSolved) # notifies about the recaptcha and lets human solve it and doesn't breaks the code 
            time.sleep(10)
        else:
            reCaptchaSolved=True
    idAppear=False
    while not idAppear:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "search")))
            # wi
            idAppear=True
        except Exception as e:
            notifyMeError('Exception Error',e)
            # if xpath=//*[@id="search"] doesn't appears then make the code sleep for some time , so that page cna load
            time.sleep(2)

    # to get the links and title of search result i need to search for <a> who have <h3> in it. 
    # if ofund those , get all and store them in this variable 
    link_elements_stable = driver.find_elements(By.XPATH, "//a[h3]")
    print(f"Found {len(link_elements_stable)} links with the stable method.")
    for link in link_elements_stable:
        print(link.get_attribute("href"))

    time.sleep(15)









if __name__ == "__main__":
    options = webdriver.ChromeOptions()
    # options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    
    
    # try:

    query=input("Enter the query : ")
    getLinksFromGoogleDotCom(query,driver)

    # finally:
    #     print("\n[INFO] All scraping finished. Closing the browser in 5 seconds...")
    #     # time.sleep(5)
        # driver.quit() 





