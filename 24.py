import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

def get_first_quote(page_url):
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")

    quote_tag = soup.find("span", class_="text")
    quote_text = quote_tag.text.strip() if quote_tag else "Цитата не найдена"

    author_tag = soup.find("small", class_="author")
    author_name = author_tag.text.strip() if author_tag else "Автор не найден"

    return quote_text, author_name


if __name__ == "__main__":
    try:
        quote, author = get_first_quote(url)
        print(f'Цитата: {quote}, Автор: {author}')

    except Exception as e:
        print("Ошибка:", e)