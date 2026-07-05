from spider import crawl_all
from cleaner import clean_data
from database import save_to_db, query_from_db
from visualizer import create_chart


def main():
    # 1. 爬取数据
    data_list = crawl_all()
    if not data_list:
        print("未爬取到任何数据，程序退出")
        return

    # 2. 清洗数据
    df = clean_data(data_list)

    # 3. 存入数据库
    save_to_db(df)

    # 4. 从数据库查询验证
    df_check = query_from_db()
    print("\n数据库中的数据:")
    print(df_check.to_string(index=False))

    # 5. 生成可视化图表
    create_chart(df)

    print("\n全部完成！")


if __name__ == "__main__":
    main()