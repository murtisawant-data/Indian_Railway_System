import requests
# url="https://quotes.toscrape.com/"
# # response=requests.get(url)
# # print(response.status_code) #200 means success
# # print(response.text[:500]) #print first 500 characters

from bs4 import BeautifulSoup
# # html=""" 
# # <html><body>
# # <h1>Welcome</h1>
# # <p>This is a test Paragraph.</p>
# # </body></html>
# # """

# soup=BeautifulSoup(html,"html.parser")

# # print(soup.h1.text)
# # print(soup.p.text)


# #step 1:send request
# url="https://quotes.toscrape.com/"
# response=requests.get(url)

# #step 2:parse HTML
# soup= BeautifulSoup(response.text,"html.parser")

# #step 3: extract quotes and authors
# quotes=soup.find_all("span",class_="text")
# authors=soup.find_all("small",class_="author")

# #step 4: display results
# for quote, author in zip(quotes, authors):
#     print(f"{author.text} said: {quote.text}") 




# url="https://books.toscrape.com/"
# response=requests.get(url)

# soup= BeautifulSoup(response.text,"html.parser")
# books = soup.find_all("article", class_="product_pod")
# for book in books:
#     title=book.h3.a["title"]
#     price=book.find("p",class_="price_color").text
#     print(f"{title}-{price}")


import requests
import csv
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

with open("quotes.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["quote", "author"])

    for quote, author in zip(quotes, authors):
        writer.writerow([quote.text, author.text])

print("Quotes saved to quotes.csv")