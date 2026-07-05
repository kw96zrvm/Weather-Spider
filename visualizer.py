from pyecharts.charts import Bar
from pyecharts import options as opts
from config import CHART_NAME


def create_chart(df):
    bar = Bar()
    bar.add_xaxis(df["city"].tolist())
    bar.add_yaxis("温度(℃)", df["temperature"].tolist())
    bar.set_global_opts(
        title_opts=opts.TitleOpts(title="全国主要城市温度对比"),
        xaxis_opts=opts.AxisOpts(name="城市"),
        yaxis_opts=opts.AxisOpts(name="温度(℃)"),
    )
    bar.render(CHART_NAME)
    print(f"图表已生成: {CHART_NAME}")