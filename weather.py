import requests
import pandas as pd
from bs4 import BeautifulSoup
import sqlite3
from pyecharts.charts import Bar
from pyecharts import options as opts
import re


# 1. 爬多个城市
def crawl_weather():
    # 城市ID：北京、上海、广州、深圳、杭州、成都
    cities = [
        {"name": "北京", "url": "https://www.weather.com.cn/weather1d/101010100.shtml"},
        {"name": "上海", "url": "https://www.weather.com.cn/weather1d/101020100.shtml"},
        {"name": "广州", "url": "https://www.weather.com.cn/weather1d/101280101.shtml"},
        {"name": "深圳", "url": "https://www.weather.com.cn/weather1d/101280601.shtml"},
        {"name": "杭州", "url": "https://www.weather.com.cn/weather1d/101210101.shtml"},
        {"name": "成都", "url": "https://www.weather.com.cn/weather1d/101270101.shtml"},
    ]

    headers = {"User-Agent": "Mozilla/5.0"}
    results = []

    for city in cities:
        try:
            response = requests.get(city["url"], headers=headers, timeout=5)
            response.encoding = "utf-8"
            soup = BeautifulSoup(response.text, "html.parser")

            temp = soup.select_one(".tem").text.strip()
            weather = soup.select_one(".wea").text.strip()

            # 提取数字（去掉℃和°）
            temp_num = re.search(r"[\d.]+", temp)
            temp_value = float(temp_num.group()) if temp_num else 0

            results.append({
                "city": city["name"],
                "temperature": temp_value,
                "weather": weather
            })
            print(f"  {city['name']}: {temp_value}°C, {weather}")
        except Exception as e:
            print(f"  {city['name']} 失败: {e}")

    return results


# 2. 清洗
def clean_data(data_list):
    df = pd.DataFrame(data_list)
    return df


# 3. 存 SQLite
def save_to_db(df):
    conn = sqlite3.connect("weather.db")
    df.to_sql("weather", conn, if_exists="replace", index=False)
    conn.close()
    print("已存入 weather.db")


# 4. 可视化
def visualize(df):
    bar = Bar()
    bar.add_xaxis(df["city"].tolist())
    bar.add_yaxis("温度(°C)", df["temperature"].tolist())
    bar.set_global_opts(title_opts=opts.TitleOpts(title="全国主要城市温度对比"))
    bar.render("weather_chart.html")
    print("已生成 weather_chart.html")


# 执行
if __name__ == "__main__":
    print("开始爬取天气数据...")
    data_list = crawl_weather()
    df = clean_data(data_list)
    save_to_db(df)
    visualize(df)
    print("完成！打开 weather_chart.html 查看图表")