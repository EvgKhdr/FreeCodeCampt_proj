import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
import numpy as np
    
def draw_cat_plot(df):
    # 5
    cat_features = ["cholesterol", "gluc", "smoke", "alco", "active", "overweight"]

    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=cat_features
    )
    df_cat = df_cat.rename(columns={"variable": "feature", "value": "value"})
    plot = sns.catplot(
        data=df_cat,
        x="feature",
        hue="value",
        col="cardio",
        kind="count"
    )


    plot.set_xticklabels(rotation=90)
    fig = plot.fig
    fig.savefig("catplot.png")
    return fig


# 10
def draw_heat_map(df):
    # 11
    df_heat = df[(df['ap_lo'] <= df['ap_hi'])&(df['height'] >= df['height'].quantile(0.025))&
                 (df['height'] <= df['height'].quantile(0.975))&(df['weight'] <= df['weight'].quantile(0.975))&
                 (df['weight'] >= df['weight'].quantile(0.025))]
    
    # 12
    corr = df_heat.corr(numeric_only=True)

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))


    
    # 14
    fig,ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm")

    # 15



    # 16
    fig.savefig('heatmap.png')
    return fig
    
    
df=pd.read_csv("C:\Projects_data_sc\Free_code_proj\medical_examination.csv")

#overweight
df["overweight"]=  np.where(df["weight"]/(df["height"]/100)**2>25,1,0)
#normalize
df["cholesterol"]=np.where(df["cholesterol"]==1,0,1)
df["gluc"]=np.where(df["gluc"]==1,0,1)

draw_cat_plot(df)
draw_heat_map(df)
