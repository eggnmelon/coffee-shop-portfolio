import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="咖啡店 Portfolio", layout="wide")
st.title("☕ 咖啡店销售分析 Portfolio")
st.write("业务问题：为什么周末卖得多，利润反而低？")

conn = sqlite3.connect("portfolio.db")

st.subheader("1. 哪个产品卖最好？")
sql1 = "SELECT p.product, SUM(o.amount) as total FROM orders o JOIN products p ON o.product_id = p.product_id GROUP BY p.product ORDER BY total DESC"
df1 = pd.read_sql(sql1, conn)
st.dataframe(df1, use_container_width=True)
st.bar_chart(df1.set_index("product"))

st.subheader("2. 哪个渠道最赚钱？")
sql2 = "SELECT channel, COUNT(*) as orders, ROUND(SUM(amount),2) as total FROM orders GROUP BY channel"
df2 = pd.read_sql(sql2, conn)
st.dataframe(df2, use_container_width=True)

st.subheader("3. 周末 vs 工作日")
sql3 = "SELECT CASE WHEN strftime('%w', order_date) IN ('0','6') THEN '周末' ELSE '工作日' END as day_type, ROUND(AVG(amount),2) as avg_order, COUNT(*) as orders FROM orders GROUP BY day_type"
df3 = pd.read_sql(sql3, conn)
st.dataframe(df3, use_container_width=True)

st.subheader("我的结论（你改成你自己的话）")
st.write("- 拿铁和抹茶拿铁贡献最多收入，但外卖单均价低，拉低了利润。")
st.write("- 周末订单多，但多是低价单，所以忙但不赚钱。")
st.write("- 建议：周末推高价套餐 + 限制外卖折扣。")
