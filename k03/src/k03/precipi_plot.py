import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import lxml
from datetime import datetime



def main(years):
    URL = "https://www.data.jma.go.jp/stats/etrn/view/monthly_s3.php?prec_no=84&block_no=47817&year=&month=&day=&view=p5"
    # URL = "stats_nagasaki.html"
    df_List = pd.read_html(URL, header=0)
    df = df_List[0]
    print(df)
    df = df.drop(columns='年の値')
    df2 = df.melt(id_vars=["年"], var_name='月', value_name='降水量')  # pd.melt() : 先週やった pivotの逆操作
    df2["年月"] = df2["年"].astype(str) + "年" + df2["月"].astype(str)
    df2['Date'] = [datetime.strptime(s,'%Y年%m月') for s in df2['年月']]
    print(df2)
    df3 = df2.drop(columns=['年','月','年月'])
    df3['降水量'] = df3['降水量'].astype(str)
    df3['降水量'] = df3['降水量'].str.extract('([ 0-9.]+)') # 「0」~「9」，「．」で構成される文字列（すなわち降水量の数値）を取り出す．
    df3["降水量"] = df3["降水量"].astype(float)
    print(df3)
    df4 = df3.dropna()
    print(df4)
    df5 = df4.set_index("Date")
    df5 = df5.sort_index()
    df5 = df5.reset_index('Date')
    print(df5)
    fig = plt.figure(figsize=(12, 6), tight_layout=True)
    rows, cols = years.shape
    dfnew_max= 0
    for i in range(rows):
        for j in range(cols):
            target_year = years[i][j]
            subplot_index = i * cols + j + 1
            dfnew = df5[
                (df5["Date"] >= datetime(target_year, 1, 1)) &
                (df5["Date"] < datetime(target_year + 1, 1, 1))
            ]
            if max(dfnew['降水量']) > dfnew_max:
                dfnew_max = max(dfnew['降水量'])
    for i in range(rows):
        for j in range(cols):
            target_year = years[i][j]
            subplot_index = i * cols + j + 1
            ax = fig.add_subplot(rows, cols, subplot_index)
            dfnew = df5[
                (df5["Date"] >= datetime(target_year, 1, 1)) &
                (df5["Date"] < datetime(target_year + 1, 1, 1))
            ]
            month = [dt.month for dt in dfnew["Date"]]
            ax.plot(month, dfnew["降水量"])
            ax.set_xlabel("Month")
            ax.set_ylabel("Precipitation (mm)")
            ax.set_title(f"Nagasaki {target_year}")
            ax.set_ylim([0, dfnew_max])
            ax.set_xlim([1, 12])
            ax.grid()
    plt.show()





