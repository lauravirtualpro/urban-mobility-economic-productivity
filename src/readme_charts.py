"""Genera la gráfica resumen del README a partir del dataset limpio.
Builds the README summary chart from the clean dataset.
Run from the repo root: python src/readme_charts.py
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/ladb_mobility_economy_2024_clean.csv')
highlight = {'bogota', 'lima'}

fig, ax = plt.subplots(figsize=(10, 6))
colors = ['#d62728' if c in highlight else '#1f77b4' for c in df['city']]
ax.scatter(df['city_gdp_capita'], df['jams_delay'], s=df['population'] / 60_000,
           c=colors, alpha=0.6, edgecolor='white')
# etiquetas solo para ciudades con congestión relevante (las pequeñas se encimarían)
for _, r in df.iterrows():
    if r['jams_delay'] > 200 or r['city'] in ('montevideo', 'brasilia'):
        name = r['city'].replace('-', ' ').title() + ('*' if r['city'] == 'santiago' else '')
        ax.annotate(name, (r['city_gdp_capita'], r['jams_delay']),
                    xytext=(6, 4), textcoords='offset points', fontsize=8)
ax.text(0.01, 0.97, '* Santiago GDP per capita value to be verified in the source data',
        transform=ax.transAxes, ha='left', va='top', fontsize=7, color='grey')
ax.axvline(df['city_gdp_capita'].median(), ls='--', c='grey', lw=0.8)
ax.text(df['city_gdp_capita'].median(), ax.get_ylim()[1] * 0.97, ' median GDP per capita',
        color='grey', fontsize=8, va='top')
ax.set_xlabel('GDP per capita (USD, 2024)')
ax.set_ylabel('Average jams delay (minutes, 2024)')
ax.set_title('Congestion vs. GDP per capita — 15 Latin American cities (bubble size = population)')
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('images/readme_congestion_vs_gdp.png', dpi=130)
print('saved images/readme_congestion_vs_gdp.png')
