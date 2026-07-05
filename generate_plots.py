import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16,
    'figure.dpi': 300
})

# Create directory for output plots
output_dir = "visualizaciones"
os.makedirs(output_dir, exist_ok=True)

# Load data
df_hist = pd.read_csv("videos_historico_limpio.csv")
df_uniq = pd.read_csv("videos_unicos_limpio.csv")

# Ensure dates are datetime
df_hist['trending_date'] = pd.to_datetime(df_hist['trending_date'])
df_uniq['trending_date'] = pd.to_datetime(df_uniq['trending_date'])
df_uniq['publish_time'] = pd.to_datetime(df_uniq['publish_time'])

# ----------------------------------------------------
# PLOT 1: Categorías de mayor tendencia (Frecuencia)
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
cat_counts = df_uniq['category_name'].value_counts().reset_index()
cat_counts.columns = ['Categoría', 'Cantidad de Videos Únicos']

sns.barplot(
    data=cat_counts,
    x='Cantidad de Videos Únicos',
    y='Categoría',
    hue='Categoría',
    palette='viridis',
    legend=False
)
plt.title("¿Qué categorías de videos son las de mayor tendencia?\n(Frecuencia de videos únicos en tendencia)", pad=15)
plt.xlabel("Número de Videos Únicos")
plt.ylabel("Categoría")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q1_categorias_tendencia.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 2: Categorías que más y menos gustan (Promedio Likes/Dislikes)
# ----------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Likes
cat_likes = df_uniq.groupby('category_name')['likes'].mean().reset_index().sort_values(by='likes', ascending=False)
sns.barplot(
    data=cat_likes,
    x='likes',
    y='category_name',
    hue='category_name',
    palette='summer',
    ax=axes[0],
    legend=False
)
axes[0].set_title("Categorías que más gustan\n(Promedio de 'Me gusta' por video)", pad=10)
axes[0].set_xlabel("Promedio de 'Me gusta'")
axes[0].set_ylabel("Categoría")

# Dislikes
cat_dislikes = df_uniq.groupby('category_name')['dislikes'].mean().reset_index().sort_values(by='dislikes', ascending=False)
sns.barplot(
    data=cat_dislikes,
    x='dislikes',
    y='category_name',
    hue='category_name',
    palette='autumn',
    ax=axes[1],
    legend=False
)
axes[1].set_title("Categorías que menos gustan\n(Promedio de 'No me gusta' por video)", pad=10)
axes[1].set_xlabel("Promedio de 'No me gusta'")
axes[1].set_ylabel("")

plt.suptitle("¿Qué categorías de videos son las que más y menos gustan?", y=0.98)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q2_categorias_likes_dislikes.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 3: Proporción Likes/Dislikes por Categoría
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
df_uniq['like_dislike_ratio'] = df_uniq['likes'] / (df_uniq['dislikes'] + 1)
cat_ld_ratio = df_uniq.groupby('category_name')['like_dislike_ratio'].mean().reset_index().sort_values(by='like_dislike_ratio', ascending=False)

sns.barplot(
    data=cat_ld_ratio,
    x='like_dislike_ratio',
    y='category_name',
    hue='category_name',
    palette='coolwarm',
    legend=False
)
plt.title("¿Qué categorías de videos tienen la mejor proporción 'Me gusta' / 'No me gusta'?\n(Promedio del ratio Likes/Dislikes por video)", pad=15)
plt.xlabel("Proporción 'Me gusta' / 'No me gusta' (Likes por cada Dislike)")
plt.ylabel("Categoría")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q3_ratio_likes_dislikes.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 4: Proporción Vistas/Comentarios por Categoría
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
df_uniq['views_comments_ratio'] = df_uniq['views'] / (df_uniq['comment_count'] + 1)
cat_vc_ratio = df_uniq.groupby('category_name')['views_comments_ratio'].mean().reset_index().sort_values(by='views_comments_ratio', ascending=True)

sns.barplot(
    data=cat_vc_ratio,
    x='views_comments_ratio',
    y='category_name',
    hue='category_name',
    palette='plasma_r',
    legend=False
)
plt.title("¿Qué categorías de videos tienen la mejor proporción 'Vistas' / 'Comentarios'?\n(Promedio de Vistas por Comentario - Menor ratio indica mayor interacción)", pad=15)
plt.xlabel("Proporción Vistas por Comentario (Vistas / Comentario)")
plt.ylabel("Categoría")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q4_ratio_views_comments.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 5: Volumen de videos en tendencia a lo largo del tiempo
# ----------------------------------------------------
plt.figure(figsize=(12, 6))
daily_vol = df_hist.groupby('trending_date').size().reset_index(name='Volume')
sns.lineplot(
    data=daily_vol,
    x='trending_date',
    y='Volume',
    color='#1f77b4',
    linewidth=2,
    label='Videos en Tendencia por Día'
)
plt.title("¿Cómo ha cambiado el volumen de los videos en tendencia a lo largo del tiempo?\n(Noviembre 2017 - Junio 2018)", pad=15)
plt.xlabel("Fecha")
plt.ylabel("Número de Videos en Tendencia")
plt.xticks(rotation=45)
plt.legend(loc='lower left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q5_volumen_tiempo.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 6: Canales que son tendencia más y menos frecuentemente
# ----------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Most frequent channels
top_channels = df_hist['channel_title'].value_counts().head(15).reset_index()
top_channels.columns = ['Canal', 'Apariciones']
sns.barplot(
    data=top_channels,
    x='Apariciones',
    y='Canal',
    hue='Canal',
    palette='crest',
    ax=axes[0],
    legend=False
)
axes[0].set_title("Canales más frecuentemente en tendencia\n(Top 15 canales con más apariciones)", pad=10)
axes[0].set_xlabel("Número de Apariciones Históricas")
axes[0].set_ylabel("Canal de YouTube")

# Note/Analysis on least frequent channels
channel_counts = df_hist['channel_title'].value_counts()
num_ones = (channel_counts == 1).sum()
total_channels = len(channel_counts)

axes[1].text(0.1, 0.6, f"Canales con Frecuencia Mínima:\n\n"
                       f"• Total de Canales Únicos: {total_channels}\n"
                       f"• Canales con exactamente 1 aparición: {num_ones}\n"
                       f"• Representan el {num_ones/total_channels*100:.2f}% del total de canales.\n\n"
                       f"Ejemplos de canales con una sola aparición:\n"
                       f"  1. Ayoub Hamraoui\n"
                       f"  2. Boujemaa Tv\n"
                       f"  3. Espacio Fundación Telefónica Madrid\n"
                       f"  4. MTV International\n"
                       f"  5. Avner\n\n"
                       f"Interpretación: La gran mayoría de los canales\n"
                       f"solo logran entrar en tendencia una única vez,\n"
                       f"mientras que unos pocos canales consolidados\n"
                       f"(como Troom Troom FR) monopolizan las tendencias.",
             fontsize=12, va='center', bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="#ced4da"))
axes[1].axis('off')
axes[1].set_title("Canales menos frecuentemente en tendencia\n(Estadísticas de aparición única)", pad=10)

plt.suptitle("¿Qué Canales de YouTube son tendencia más y menos frecuentemente?", y=0.98)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q6_canales_frecuencia.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 7: Geografía del país (Estados)
# ----------------------------------------------------
state_metrics = df_uniq.groupby('state')[['views', 'likes', 'dislikes']].sum().reset_index()
state_metrics_sorted = state_metrics.sort_values(by='views', ascending=False)

fig, axes = plt.subplots(3, 1, figsize=(12, 14), sharex=False)

# Views by state
sns.barplot(
    data=state_metrics_sorted,
    x='views',
    y='state',
    hue='state',
    palette='Blues_r',
    ax=axes[0],
    legend=False
)
axes[0].set_title("Vistas Totales por Estado/Región", pad=8)
axes[0].set_xlabel("Vistas Totales")
axes[0].set_ylabel("Estado/Región")

# Likes by state
state_likes_sorted = state_metrics.sort_values(by='likes', ascending=False)
sns.barplot(
    data=state_likes_sorted,
    x='likes',
    y='state',
    hue='state',
    palette='Greens_r',
    ax=axes[1],
    legend=False
)
axes[1].set_title("Me Gusta Totales por Estado/Región", pad=8)
axes[1].set_xlabel("Me Gusta Totales")
axes[1].set_ylabel("Estado/Región")

# Dislikes by state
state_dislikes_sorted = state_metrics.sort_values(by='dislikes', ascending=False)
sns.barplot(
    data=state_dislikes_sorted,
    x='dislikes',
    y='state',
    hue='state',
    palette='Oranges_r',
    ax=axes[2],
    legend=False
)
axes[2].set_title("No Me Gusta Totales por Estado/Región", pad=8)
axes[2].set_xlabel("No Me Gusta Totales")
axes[2].set_ylabel("Estado/Región")

plt.suptitle("¿En qué Estados se presenta el mayor número de Vistas, Me gusta y No me gusta?", y=0.99)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q7_geografia_estados.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 8: Videos en tendencia y comentarios positivos (Proxy)
# ----------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Approval rate KDE/Histogram
df_uniq['approval_rate'] = df_uniq['likes'] / (df_uniq['likes'] + df_uniq['dislikes']).replace(0, 1)
sns.histplot(
    data=df_uniq,
    x='approval_rate',
    kde=True,
    color='seagreen',
    bins=30,
    ax=axes[0]
)
axes[0].set_title("Distribución de la Tasa de Aprobación por Video\n(Tasa de Aprobación = Likes / [Likes + Dislikes])", pad=10)
axes[0].set_xlabel("Tasa de Aprobación (0.0 a 1.0)")
axes[0].set_ylabel("Frecuencia (Cantidad de Videos)")
axes[0].axvline(df_uniq['approval_rate'].mean(), color='red', linestyle='--', label=f"Promedio: {df_uniq['approval_rate'].mean()*100:.2f}%")
axes[0].axvline(df_uniq['approval_rate'].median(), color='blue', linestyle='-.', label=f"Mediana: {df_uniq['approval_rate'].median()*100:.2f}%")
axes[0].legend()

# Scatter plot Comments vs Likes
sns.regplot(
    data=df_uniq,
    x='comment_count',
    y='likes',
    scatter_kws={'alpha': 0.4, 'color': '#1f77b4'},
    line_kws={'color': 'red', 'linewidth': 2},
    ax=axes[1]
)
corr_coef = df_uniq['comment_count'].corr(df_uniq['likes'])
axes[1].set_title(f"Relación entre Comentarios y Me Gusta\n(Correlación de Pearson: {corr_coef:.4f})", pad=10)
axes[1].set_xlabel("Número de Comentarios")
axes[1].set_ylabel("Número de 'Me gusta'")

plt.suptitle("¿Los videos en tendencia son los que mayor cantidad de comentarios positivos reciben?\n(Análisis mediante tasa de aprobación y correlación)", y=0.98)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q8_comentarios_positivos.png"), dpi=300)
plt.close()

# ----------------------------------------------------
# PLOT 9: Factibilidad de Predicción
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
model_names = [
    'Predecir Likes\n(con Views, Dislikes, Comments)\n[Concurrentes]', 
    'Predecir Views\n(con Likes, Dislikes, Comments)\n[Concurrentes]', 
    'Predecir Views\n(con Metadatos de Publicación)\n[Antes de Publicar]'
]
r2_scores = [0.8993, 0.6722, -0.1354]
colors = ['#2ca02c', '#ff7f0e', '#d62728'] # Green, Orange, Red

bars = plt.bar(model_names, r2_scores, color=colors, width=0.5, edgecolor='black')
plt.axhline(0, color='black', linewidth=1)
plt.title("¿Es factible predecir el número de 'Vistas', 'Me gusta' o 'No me gusta'?\n(Evaluación del Coeficiente de Determinación R²)", pad=15)
plt.ylabel("Coeficiente R² (Precisión del Modelo)")
plt.ylim(-0.3, 1.15)

# Add values on top of bars
for bar in bars:
    height = bar.get_height()
    label_y = height + 0.02 if height >= 0 else height - 0.07
    plt.text(
        bar.get_x() + bar.get_width()/2.0,
        label_y,
        f"R² = {height:.4f}",
        ha='center',
        va='bottom',
        fontweight='bold',
        fontsize=11,
        color='black'
    )

# Annotation box explaining prediction feasibility
plt.text(1.5, 0.3, "Interpretación de Factibilidad:\n\n"
                   "✔ LIKES (R² = 90%): Altamente predecible si se conocen\n"
                   "   las vistas y comentarios concurrentes.\n"
                   "✔ VISTAS (R² = 67%): Moderadamente predecible con datos\n"
                   "   de interacción concurrentes.\n"
                   "✖ VISTAS CON METADATOS (R² < 0): Imposible de predecir\n"
                   "   con variables previas a la publicación (categoría,\n"
                   "   título, etiquetas). La viralidad es orgánica y\n"
                   "   depende de factores externos al metadato.",
         fontsize=11, bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="#ced4da"))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "q9_factibilidad_prediccion.png"), dpi=300)
plt.close()

print("All plots generated and saved in the 'visualizaciones' directory.")
