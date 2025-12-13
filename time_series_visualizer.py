import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv(r"fcc-forum-pageviews.csv",parse_dates=[0])

# Clean data
df = df[(df["value"]>=df["value"].quantile(0.025))|(df["value"]<=df["value"].quantile(0.025))]


def draw_line_plot(df):
    # Draw line plot
    plot = sns.lineplot(data=df, x="date", y="value")
    plot.set_xlabel("Date")
    plot.set_ylabel("Page Views")
    plot.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")

    # Get the figure from the Axes
    fig = plot.get_figure()

    # Save image and return fig
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot(df):
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df_bar = df.groupby(['year', 'month'])['value'].mean().reset_index()
    plot = sns.barplot(data=df_bar,
    x='year',
    y='value',
    hue='month')
    plot.set_xlabel("Years")
    plot.set_ylabel("Average Page Views")
    plot.legend(title='Months')


    fig = plot.get_figure()

    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot(df):
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", 
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    

    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]
    df_box['month'] = pd.Categorical(df_box['month'],
                                 categories=month_order,
                                 ordered=True)
    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    sns.boxplot(x=df_box["year"], y=df_box["value"],ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Value")

    sns.boxplot(x=df_box["month"], y=df_box["value"],ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Value")


    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig


