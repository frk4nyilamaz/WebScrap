from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time 
from selenium.common.exceptions import NoSuchElementException

cService = webdriver.ChromeService(executable_path="C://Users//furka//OneDrive//Masaüstü//Scrap tüm dosyalar//chromedriver.exe")
browser = webdriver.Chrome(service = cService)

browser.get("https://www.instagram.com/accounts/login/")
time.sleep(3)

def check_exists_by_xpath(xpath):
    try:
        browser.find_element(By.XPATH, xpath)
    except NoSuchElementException:
        return False
    return True

username = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/section/main/div/div/div[1]/div[2]/form/div/div[1]/div/label/input")
password = browser.find_element(By.XPATH , "/html/body/div[2]/div/div/div[2]/div/div/div[1]/section/main/div/div/div[1]/div[2]/form/div/div[2]/div/label/input  ")

username.click()
username.send_keys("XXX")
time.sleep(2)
password.click()
password.send_keys("XXX")
time.sleep(2)

logBut = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/section/main/div/div/div[1]/div[2]/form/div/div[3]")
logBut.click()
time.sleep(5)

not_now = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/section/main/div/div/div/div/div")
not_now.click()
time.sleep(2)

not_now2 = browser.find_element(By.XPATH, "/html/body/div[3]/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[3]/button[2]")
not_now2.click()
time.sleep(1.5)

page = browser.get("https://www.instagram.com/umutakucom/reels/")
commentList=[]
time.sleep(3)

video = browser.find_element(By.XPATH,"/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/div[2]/section/main/div/div[3]/div/div/div[1]/div[1]/div/a/div[2]")
video.click()
time.sleep(21111)

a,b = 0,0
if check_exists_by_xpath("/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
      a = 6
elif check_exists_by_xpath("/html/body/div[7]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
      a = 7
elif check_exists_by_xpath("/html/body/div[8]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
      a = 8

i=1                            
while check_exists_by_xpath(f"/html/body/div[{a}]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span") : #Diğer videoya geç tuşu yok olana kadar  
        #Yorumlar:
        while check_exists_by_xpath(f"/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[2]/div/article/div/div[2]/div/div/div[2]/div[1]/ul/div[3]/div/div/div[{i}]/ul/div/li/div/div/div[2]/div[1]/span"):
                comments = browser.find_elements(By.XPATH,f"/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[2]/div/article/div/div[2]/div/div/div[2]/div[1]/ul/div[3]/div/div/div[{i}]/ul/div/li/div/div/div[2]/div[1]/span")
                for comment in comments:
                    commentList.append(comment.text)
                i+=1
        i = 1
        time.sleep(2)
        if check_exists_by_xpath("/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
            b = 6
        elif check_exists_by_xpath("/html/body/div[7]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
            b = 7
        elif check_exists_by_xpath("/html/body/div[8]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span"):
            b = 8
        nextVid = browser.find_element(By.XPATH, f"/html/body/div[{b}]/div[1]/div/div[3]/div/div/div/div/div[1]/div/div/div/button/div/span")
        nextVid.click()
        time.sleep(2)

        # # mecburen ekledik başka bir çözüm yöntemi bulunur. + tuşu mecburen basmak gerekiyor.
        # while check_exists_by_xpath("/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[2]/div/article/div/div[2]/div/div/div[2]/div[1]/ul/div[3]/div/div/li/div/button"):
        #     arti = browser.find_element(By.XPATH, "/html/body/div[6]/div[1]/div/div[3]/div/div/div/div/div[2]/div/article/div/div[2]/div/div/div[2]/div[1]/ul/div[3]/div/div/li/div/button")
        #     arti.click()

with open("NEW.txt","a", encoding="UTF-8") as file:
        for yorum in commentList:
            file.write(f"{yorum}\n")