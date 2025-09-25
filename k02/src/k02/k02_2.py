import pandas as pd

def main():
    # ここに処理を書く（インデントに気をつけよ）
    from importlib import resources
    from k02 import data
    
    data_path = resources.files(data)
    fpath = data_path.joinpath("heights14.csv")
    
    df = pd.read_csv(fpath)
    df

    # columnsを変数名が並んでる列名，今回は "Q"
    # valuesを各変数の値が並んでる列名，今回は "A"
    # indexを固定する列名のリスト，今回は ["ID"]
    # としてピボット
    df2 = df.pivot(columns="Q", values="A", index=["ID"])
    df2


    df2['性別'] = pd.Categorical(df2['性別'], categories={'男','女'}, ordered=False)
    df2['身長'] = df2['身長'].astype(float)
    df2


    df_M = df2[df2["性別"] == "男"]
    N_M = len(df_M)
    print("==男==")
    se_M_height = df_M["身長"]
    M_mean = se_M_height.mean()
    M_var = se_M_height.var(ddof=0)  # 分散
    M_u = N_M/(N_M-1) * M_var
    M_SE = (M_u/N_M) ** 0.5
    print(f"別の標本の平均の68%信頼区間:{M_mean:.2f} ± {M_SE:.2f} cm")

    print("")

    df_W = df2[df2["性別"] == "女"]
    N_W = len(df_W)
    print("==女==")
    se_W_height = df_W["身長"]
    W_mean = se_W_height.mean()
    W_var = se_W_height.var(ddof=0)  # 分散
    W_u = N_W/(N_W-1) * W_var
    W_SE = (W_u/N_W) ** 0.5
    print(f"別の標本の平均の68%信頼区間:{W_mean:.2f} ± {W_SE:.2f} cm")

if __name__ == '__main__': main()