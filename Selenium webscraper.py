from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time



driver = webdriver.Chrome()
driver.get("https://www.youtube.com/@producer_montrello/videos")

wait = WebDriverWait(driver, 10)

last_height = driver.execute_script("return document.documentElement.scrollHeight")
scroll_pause = 2  # seconds

while True:
    driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
    time.sleep(scroll_pause)
    new_height = driver.execute_script("return document.documentElement.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

videos = wait.until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ytd-rich-item-renderer"))
)
video_list = []

for video in videos:
    try:
        title = video.find_element(By.ID, "video-title-link").text
        views = video.find_element(By.XPATH, './/*[@id="metadata-line"]/span[1]').text
        when = video.find_element(By.XPATH, './/*[@id="metadata-line"]/span[2]').text

        video_data = {
            "Title": title,
            "Views": views,
            "Upload Date": when
        }

        
        video_list.append(video_data)
    except:
        pass


driver.quit()

df = pd.DataFrame(video_list)

# Data Cleaning Section

df.head()
df.info()
df.isnull().sum()
df = df.dropna()
df = df.drop_duplicates()
df.head()
df.info()
# Not needed cleaning codes because, it's already satified or not needed

#1.df = df[["name", "symbol", "current_price", "market_cap"]]
#2.df["current_price"] = pd.to_numeric(df["current_price"], errors="coerce")

df.to_csv("youtube_videos.csv", index=False)







