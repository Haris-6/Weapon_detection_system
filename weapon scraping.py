
"""
@author: Muhammad Haris Tariq
"""
 #selenium is use for data browsing and beautifulSoup + Request for scraping and downloading


from selenium import webdriver   #controls browsers (Chrome, Firefox, etc.).
from selenium.webdriver.common.by import By  #lets you find elements (By.ID, By.CLASS_NAME, By.TAG_NAME, etc.).
from selenium.webdriver.common.keys import Keys #allows keyboard key presses (like Keys.END to scroll down).
from selenium.webdriver.support.ui import WebDriverWait #for waiting until elements load (important in dynamic websites).
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options #lets you pass settings to Chrome (headless mode, disable popups)
from selenium.webdriver.chrome.service import Service #required to tell Selenium how to start ChromeDriver.
from webdriver_manager.chrome import ChromeDriverManager #WebDriver Manager automatically downloads the right ChromeDriver version for your Chrome.
from bs4 import BeautifulSoup  #parses HTML so you can search for tags (img, div, etc.).
import os
import time
import random #for randomizing delays (reduces bot detection risk).
import requests #for downloading the actual images from URLs. and dor api call


opt = Options()  #creating broweser option for disabling things
opt.add_argument("--disable-notifications")
opt.add_argument("--disable-infobars")
opt.add_argument("--start-maximized")
opt.add_argument('--disable-blink-features=AutomationControlled')  # prevents bot detection
opt.add_argument('--headless')  # runs in the background


cservice = Service(ChromeDriverManager().install()) #starts ChromeDriver using WebDriver Manager.
driver = webdriver.Chrome(service=cservice, options=opt)  #launches Chrome with our options.
wait = WebDriverWait(driver, 10) #reusable object to wait up to 10 seconds for elements.

#Defines a function to search Google Images for a given term and download them.
def find_and_download(name):
    # function to download an image
    def download_image(img_url, folder, img_name):
        try:
            img_data = requests.get(img_url, timeout=10).content
            with open(os.path.join(folder, img_name), 'wb') as img_file:
                img_file.write(img_data)
            print(f"Downloaded: {img_name}")
        except Exception as e:
            print(f"Error downloading {img_name}: {e}")
    
    # search query
    search_query = name  #element name that we want to search
    url = f"https://www.google.com/search?q={search_query}&tbm=isch"
    
    # open Google Images
    driver.get(url)
    
    # scroll down to load more images
    for _ in range(3):  # Scroll 5 times
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
        time.sleep(random.uniform(2, 4))  # Random sleep to avoid detection and Adds random sleep to mimic human browsing.
    
    # extract image URLs
    page = driver.page_source #Gets the HTML of the page.
    soup = BeautifulSoup(page, 'html.parser') #Parses it with BeautifulSoup.
    all_images = soup.find_all("img") #Finds all <img> tags.
    
    # process image urls
    image_links = []
    for img in all_images:
        src = img.get("data-src") or img.get("src")  # Prefer data-src if available
        if src and "http" in src:
            image_links.append(src)
    
    print(f"Found {len(image_links)} images.")
    
    # create folder to save images
    save_folder = os.path.join(os.getcwd(), search_query + "_images")
    os.makedirs(save_folder, exist_ok=True)
    
    # download images
    for i, img_url in enumerate(image_links[:100]):  # Download first 100 images
        img_name = f"{search_query}_{i+1}.jpg"
        download_image(img_url, save_folder, img_name)
        time.sleep(random.uniform(1, 3))  # Random delay
    
            
    # driver.quit()  # close the browser
    print(f"All images saved in: {save_folder}")

weapons = ['pistol']
for i in weapons:
    find_and_download(i)
    print(f'Downloaded all {i} images')