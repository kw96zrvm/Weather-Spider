# 全国天气数据采集与分析系统

## 项目简介
爬取全国主要城市实时天气数据，使用pandas进行数据清洗后存入SQLite数据库，最后通过pyecharts生成可视化图表展示温度对比。

## 技术栈
Python、requests、BeautifulSoup、pandas、SQLite、pyecharts

## 项目流程
```
爬取网页 -> 解析HTML -> 数据清洗 -> 存入SQLite -> 可视化展示
```

## 使用方法
```bash
pip install -r requirements.txt
python main.py
```

## 项目结构
```
weather_crawler/
├── README.md              # 项目说明
├── requirements.txt       # 依赖库列表
├── config.py              # 配置文件
├── spider.py              # 爬虫模块
├── cleaner.py             # 数据清洗模块
├── database.py            # 数据库模块
├── visualizer.py          # 可视化模块
├── main.py                # 程序入口
└── weather_chart.html     # 生成的可视化图表
```