import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
import numpy as np

# Compatibilidade: versões novas do NumPy removeram np.float, mas o seaborn antigo ainda usa
if not hasattr(np, "float"):
    np.float = float

register_matplotlib_converters()

# Carrega o CSV, converte 'date' para datetime e usa como índice
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Remove outliers extremos (abaixo do 2.5% e acima do 97.5%)
low, high = df['value'].quantile([0.025, 0.975])
df = df[(df['value'] >= low) & (df['value'] <= high)]


def draw_line_plot():
    """Linha diária de page views no período completo."""
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df.index, df['value'])
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    """Barras: média mensal por ano (Years x Months)."""
    # Cria colunas auxiliares de ano e mês
    df_bar = df.copy()
    df_bar['Year'] = df_bar.index.year
    df_bar['Month'] = df_bar.index.month_name()

    # Tabela: média de 'value' por (Year, Month), com meses na ordem correta
    month_order = [
        'January','February','March','April','May','June',
        'July','August','September','October','November','December'
    ]
    table = (df_bar.groupby(['Year', 'Month'])['value'].mean()
                    .unstack().reindex(columns=month_order))

    # Desenha o gráfico de barras
    fig = table.plot(kind='bar', figsize=(12, 10)).get_figure()
    ax = plt.gca()
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')
    fig.tight_layout()
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    """Dois boxplots: por ano (tendência) e por mês (sazonalidade)."""
    # Prepara colunas 'year' e 'month' abreviado
    df_box = df.copy().reset_index()
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')
    month_abbr = [
        'Jan','Feb','Mar','Apr','May','Jun',
        'Jul','Aug','Sep','Oct','Nov','Dec'
    ]
    df_box['month'] = pd.Categorical(df_box['month'], categories=month_abbr, ordered=True)

    # Cria a figura com dois eixos
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    # Boxplot por ano
    sns.boxplot(ax=axes[0], data=df_box, x='year', y='value')
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Boxplot por mês
    sns.boxplot(ax=axes[1], data=df_box, x='month', y='value')
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.tight_layout()
    fig.savefig('box_plot.png')
    return fig
