import requests
from bs4 import BeautifulSoup

url = "https://habr.com/ru/companies/gnivc/news/1037538/"

def get_article_info(profile_url):
    response = requests.get(profile_url)
    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find("h1", class_="tm-title")
    title = title_tag.text.strip() if title_tag else "Не найдено"

    author_tag = soup.find("a", class_="tm-user-info__username")
    author = author_tag.text.strip() if author_tag else "Не найден"

    date_tag = soup.find("time")
    date = (
        date_tag.get("title") or date_tag.text.strip()
        if date_tag
        else "Не найдена"
    )

    return title, author, date


if __name__ == "__main__":
    try:
        title, author, date = get_article_info(url)

        print(f"Название статьи: {title}")
        print(f"Автор: {author}")
        print(f"Дата публикации: {date}")

    except Exception as e:
        print("Ошибка:", e)