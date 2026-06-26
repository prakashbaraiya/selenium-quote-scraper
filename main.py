from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome()

driver.get("https://quotes.toscrape.com/")
time.sleep(2)

quotes = driver.find_elements(By.CLASS_NAME, "quote")

data = []

for quote in quotes:
    text = quote.find_element(By.CLASS_NAME, "text").text
    author = quote.find_element(By.CLASS_NAME, "author").text

    data.append({
        "Quote": text,
        "Author": author
    })

driver.quit()

df = pd.DataFrame(data)
df.to_csv("quotes.csv", index=False)

print("✅ Data saved to quotes.csv")

print("Quotes saved successfully!")