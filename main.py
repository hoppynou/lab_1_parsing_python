import requests
from bs4 import BeautifulSoup

def parse_habr():
    url = 'https://habr.com/ru/news/1030594/'
    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")

    title_block = soup.find('h1', class_='tm-title')
    title = title_block.get_text(strip=True) if title_block else "Заголовок не найден"

    tags_list = [tag.get_text(strip=True) for tag in soup.select('.tag-list .link')]

    comments_block = soup.find('span', class_='tm-article-comments-counter-link__value')
    if not comments_block:
        comments_block = soup.find('span', class_='value')
    comments = comments_block.get_text(strip=True) if comments_block else "0"

    votes_block = soup.find('span', class_='tm-votes-lever__score-counter')
    votes = votes_block.get_text(strip=True) if votes_block else "0"

    print("--- Результаты парсинга ---")
    print(f"Заголовок: {title}")
    print(f"Теги: {', '.join(tags_list) if tags_list else 'Не найдены'}")
    print(f"Комментарии: {comments}")
    print(f"Рейтинг: {votes}")
    print("---------------------------")

if __name__ == '__main__':
    parse_habr()