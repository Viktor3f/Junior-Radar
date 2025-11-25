import requests
from bs4 import BeautifulSoup
import json

KEYWORDS = {
    "стажировка", "python", "junior", "backend", "frontend",
    "разработка", "программирование", "ai", "ml", "data science",
    "devops", "api", "веб", "фронтенд", "бэкенд", "it"
}
def contains_keyword(title, keywords):
    title_lower=title.lower()
    for word in keywords:
        if word in title_lower:
            return True
    return False

def fetch_habr_articles():
    url = "https://habr.com/ru/all/"

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    articles = []

    article_blocks = soup.find_all("article", class_ = "tm-articles-list__item")
    for block in article_blocks:
        title_tag = block.find("h2", class_ = "tm-title")
        if not title_tag:
            continue
        title = title_tag.get_text(strip = True)
        relative_url = title_tag.find("a")['href']
        full_url = "https://habr.com" + relative_url

        time_tag = block.find("time")
        date_str = time_tag.get("datetime") if time_tag else None

        articles.append({
        "title": title,
        "date": date_str,
        "url": full_url
        })

    return articles

if __name__ == "__main__":
    articles = fetch_habr_articles()
    print(f"\n Статей получено: {len(articles)}")

    relevant_articles = []
    for article in articles:
        if contains_keyword(article["title"], KEYWORDS):
            relevant_articles.append(article)
    print(f"\n Статей по ключевым словам: {len(relevant_articles)}")
    for art in relevant_articles:
        print(f"- {art['title']} ({art['date']})\n  {art['url']}\n")

    f = open("habr_it_news.json", "w", encoding="utf-8")
    json.dump(relevant_articles, f, ensure_ascii = False, indent = 2)
    f.close()
    print("Результат сохранён в habr_it_news.json")







