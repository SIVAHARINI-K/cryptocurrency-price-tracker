from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
options = Options()
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.get("https://coinmarketcap.com/")
time.sleep(6)
rows = driver.find_elements(By.XPATH, "//tbody/tr")
data = []
for row in rows:
    try:
        cols = row.find_elements(By.TAG_NAME, "td")
        name = cols[2].find_element(By.XPATH, ".//p[1]").text
        if "Index" in name:
            continue
        rank = cols[1].text
        price = cols[3].text
        change = cols[5].text
        market_cap = cols[7].text
        data.append([rank, name, price, change, market_cap])
        if len(data) == 10:
            break
    except:
        continue
driver.quit()
df = pd.DataFrame(data, columns=["Rank", "Coin Name", "Price", "24-hour Change", "Market Cap"])
df.to_csv("crypto_prices.csv", index=False)
print(df.to_string(index=False))
