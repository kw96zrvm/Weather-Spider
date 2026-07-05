import requests
from bs4 import BeautifulSoup
from config import CITIES, HEADERS


def crawl_city(name, url):
    try:
        resp = requests.get(url, headers=HEADERS, timeout=5)
        resp.encoding = "utf-8"
        soup = BeautifulSoup(resp.text, "html.parser")
        temp = soup.select_one(".tem").text.strip()
        weather = soup.select_one(".wea").text.strip()
        print(f"  [OK] {name}: {temp}, {weather}")
        return {"city": name, "temperature": temp, "weather": weather}
    except Exception as e:
        print(f"  [FAIL] {name}: {e}")
        return None


def crawl_all():
    print("开始爬取天气数据...")
    results = []
    for city in CITIES:
        data = crawl_city(city["name"], city["url"])
        if data:
            results.append(data)
    print(f"爬取完成，共 {len(results)} 条数据")
    return results