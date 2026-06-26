from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome()

driver.get("https://quotes.toscrape.com/")

data = []

while True:
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    for quote in quotes:

        text = quote.find_element(By.CLASS_NAME, "text").text
        
        author = quote.find_element(By.CLASS_NAME, "author").text

        tags = quote.find_elements(By.CLASS_NAME, "tag")
        tag_text = ", ".join(tag.text for tag in tags)

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": tag_text
        })

    try:
        next_button = driver.find_element(By.CSS_SELECTOR, ".next a")
        next_button.click()
        time.sleep(1)
    except:
        break

driver.quit()

df = pd.DataFrame(data)
df.to_excel("quotes.xlsx", index=False)

print(f"Saved {len(data)} quotes to quotes.xlsx")