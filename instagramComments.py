from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
from selenium.common.exceptions import NoSuchElementException

cService = webdriver.ChromeService(executable_path="C:\\Users\\furka\\OneDrive\\Masaüstü\\Scrap tüm dosyalar\\chromedriver.exe")
browser = webdriver.Chrome(service = cService)

browser.get("https://www.instagram.com/accounts/login/")
time.sleep(3)

def check_exists_by_xpath(xpath):
    try:
        browser.find_element(By.XPATH, xpath)
    except NoSuchElementException:
        return False
    return True

def check_exist_by_class(className):
    try:
        browser.find_element(By.CLASS_NAME, className)
    except NoSuchElementException:
        return False
    return True

username = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/section/main/div/div/div[1]/div[2]/form/div/div[1]/div/label/input")
password = browser.find_element(By.XPATH , "/html/body/div[2]/div/div/div[2]/div/div/div[1]/section/main/div/div/div[1]/div[2]/form/div/div[2]/div/label/input  ")

username.click()
username.send_keys("XXX")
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
"""///"""
reels = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[1]/div/div/div/div/div[2]/div[4]/span/div/a/div")
reels.click()
time.sleep(5)

yorum_adedi_kismi = browser.find_element(By.XPATH,"/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/section/main/div[2]/div[1]/div/div[2]/div[2]/div/div/div/div/span/span")
a =  float(yorum_adedi_kismi.text)
yorumSayisi = int(a)

comment_section = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/section/main/div[2]/div[1]/div/div[2]/div[2]/div")
comment_section.click()
time.sleep(3)


# video = browser.get("https://www.instagram.com/reels/C30LcnFuQnk/")
# video = browser.get("https://www.instagram.com/reels/C3PoYMBIyuJ/")
# time.sleep(1)
# comment_section = browser.find_element(By.XPATH, "/html/body/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div[2]/section/main/div[2]/div[1]/div/div[2]/div[2]/div")
# comment_section.click()
# time.sleep(3)

commentsDiv = browser.find_element(By.XPATH,"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]")

usernameList,commentsList, likesList, yanitList, yanitKullanici = [],[],[],[],[]
i = 1
while check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/span") or check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/img"):
    if check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/div/div/span"):
        seeReplies=browser.find_element(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/div/div/span")
        seeReplies.click()
        time.sleep(1)

        while check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/div[2]/div/span"):
            seeOtherReplies = browser.find_element(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/div[2]/div/span")
            seeOtherReplies.click()
            time.sleep(1)
        j = 1
        while check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/ul/div[{j}]/div/div[2]/div[1]/div[1]/div/div[2]/span"):      
            yanitlar = browser.find_elements(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/ul/div[{j}]/div/div[2]/div[1]/div[1]/div/div[2]/span")
            yanitUser = browser.find_element(By.XPATH,f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[2]/ul/div[{j}]/div/div[2]/div[1]/div[1]/div/div[1]/span[1]/span/div/a/div/div/span")
            for yanit in yanitlar:
                yanitList.append(yanit.text)
            yanitKullanici.append(yanitUser.text)
            j+=1
    if check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/span"):
        usernames = browser.find_elements(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/div[1]/span[1]/span/div/a/div/div/span")
        for username in usernames:
            usernameList.append(username.text)
            
        comments = browser.find_elements(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/span")
        for comment in comments:
            commentsList.append(comment.text)

        likes    = browser.find_elements(By.XPATH, f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[2]/div[1]/span/span")
        for like in likes:
            likesList.append(like.text)
        
    elif check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/img"):
        usernameList.append("gif")
        commentsList.append("gif")
        likesList.append("gif")
    i+=1
    if not (check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/div[2]/span") or  check_exists_by_xpath(f"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div/div/div[1]/div[1]/div/div/div/div[1]/div/div[2]/div[2]/div[{i}]/div[1]/div/div[2]/div[1]/div[1]/div/img")) :
        browser.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight" , commentsDiv)
        time.sleep(2)

with open("generalComments2.txt", "a", encoding="UTF-8") as file:
        file.write("KİŞİ      YORUM      BEĞENİ SAYISI\n")
        for yorum, takipci, begeni in zip(usernameList,  commentsList, likesList):
            file.write(f"{takipci}: {yorum}: {begeni}\n")
        file.write("\n")
            
with open("Yanıtlar2.txt" ,"a" , encoding="UTF-8") as file:
    for yanitKull2, yanit2 in zip(yanitKullanici,yanitList):
        file.write(f"{yanitKull2}: {yanit2}\n")
    file.write("\n")
