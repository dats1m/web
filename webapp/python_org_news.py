import requests
from bs4 import BeautifulSoup

def get_html(url):
    try:
        result = requests.get(url)
        result.raise_for_status()
        return result.text
    except(requests.RequestException, ValueError):
        print("Сетевая ошибка")
        return False

def get_python_news():
    html = get_html("https://www.python.org/blogs/")
    if html:
        soup = BeautifulSoup(html, "html.parser")
        all_news = soup.find("ul", class_ = "list-recent-posts menu").findAll("li")
        # all_news = all_news.findAll("li") тоже самое!
        result_news = []
        for news in all_news:
            title = news.find("a").text
            url = news.find("a")["href"]
            published = news.find("time").text
            result_news.append({
                "title": title,
                "url": url,
                "published": published
            })
        return result_news
    return False

def get_events():
    html = get_html("https://www.python.org/events/python-events/")
    if html: 
        soup = BeautifulSoup(html, "html.parser")
        all_events = soup.find("ul", class_ = "list-recent-events menu").findAll("li")
        result_events = []
        for events in all_events:
            title = events.find("a").text
            url = events.find("a")["href"]
            data = events.find("time").text
            result_events.append({

                "title": title,
                "url": url,
                "data": data
            })
        return result_events
    return False