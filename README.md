# Análisis de Videos Trending en YouTube (Proyecto)

## Objetivo del proyecto

Analizar características de videos que aparecen en la sección "Trending" de YouTube (volumen, categorías, canales, geografía y positividad de la interacción) y evaluar la factibilidad de predecir métricas de engagement usando modelos de regresión.

## Alumnos participantes

- Antony Rodrigo Quito Anccasi
- Jose Andres Diaz Orihuela
- Mateo Alonso Monge Jiménez
- Lieserl Noemi Ayala Condori

## Descripción del conjunto de datos

El proyecto usa dos conjuntos principales ya procesados:

- `videos_historico_limpio.csv` — histórico de apariciones en trending (uso en análisis temporal).
- `videos_unicos_limpio.csv` — registro único por video con métricas agregadas (uso en la mayoría de gráficas).
  Otros archivos relevantes:
- [FR_category_id.json](FR_category_id.json) (mapeo de categorías)
- [FRvideos_cc50_202101.csv](FRvideos_cc50_202101.csv) (origen de datos bruto)
- [Trending_YouTube_Video_Statistics.ipynb](Trending_YouTube_Video_Statistics.ipynb) (notebook de análisis exploratorio)

## Resultados clave y conclusiones

- Las categorías de Entertainment, People & Blogs y Sports concentran más de la mitad de los videos únicos en tendencia. Esto sugiere que el público francés prefiere de manera consistente el contenido de entretenimiento ligero, el seguimiento de personalidades y los eventos deportivos, siendo los pilares fundamentales del consumo masivo diario.
- La categoría Music domina abrumadoramente en el volumen total de interacciones, siendo la que más 'Me gusta' y 'No me gusta' genera (excluyendo los videos sin categoría). Esto demuestra que los videos musicales tienen el mayor alcance y generan reacciones altamente imparciales, impulsando el mayor volumen absoluto de interacciones de toda la plataforma.
  -Aunque la música atrae mayor volumen total de likes, la categoría Pets & Animals goza de la mejor recepción proporcional (más de 112 'Me gusta' por cada 'No me gusta'). El contenido de mascotas y animales es universalmente apreciado y raramente polariza a la audiencia, brindando el entorno de mayor positividad.
- Aunque la música atrae mayor volumen total de likes, la categoría Pets & Animals goza de la mejor recepción proporcional (más de 112 'Me gusta' por cada 'No me gusta'). El contenido de mascotas y animales es universalmente apreciado y raramente polariza a la audiencia, brindando el entorno de mayor positividad.
- Categorías como Howto & Style y Pets & Animals requieren muchas menos vistas para generar un comentario (alta tasa de engagement conversacional). En contraste, categorías de consumo pasivo como Science & Technology requieren miles de vistas para generar una discusión. Los tutoriales y el estilo de vida fomentan activamente la participación comunitaria.
- El volumen diario de videos en tendencia forma una línea casi horizontal en el límite del sistema (aproximadamente 200 videos diarios). Esto reafirma que YouTube refresca el panel de tendencias continuamente para rellenar este cupo, manteniendo un escaparate estable independientemente del volumen total de videos subidos a la plataforma.
- Existe un claro patrón de 'monopolio vs. rareza': un puñado de canales consolidados logra meter decenas de videos en tendencias repetidamente, mientras que más del 60% de los canales presentes (2,765) aparecen una única vez ('one-hit wonders'). El algoritmo favorece a canales consistentes, pero aún permite fenómenos virales espontáneos.
- El consumo y las interacciones (Vistas y Likes) están fuertemente concentrados en las regiones con mayor densidad demográfica y desarrollo urbano, como Île-de-France (París), Provence-Alpes-Côte d'Azur y Centre. Las tendencias de YouTube reflejan y escalan proporcionalmente con la demografía y conectividad de la población.
- Aunque no se dispone del texto de los comentarios para realizar un análisis de sentimiento directo, se utilizó la tasa de aprobación (proporción de 'Me gusta' frente al total de calificaciones) como un indicador de positividad. El análisis revela que la tasa de aprobación promedio de los videos en tendencia es extremadamente alta (supera el 91%). Además, existe una correlación muy fuerte (r = 0.85) entre la cantidad de comentarios y los 'Me gusta'. Esto nos permite concluir que los videos en tendencia sí reciben una interacción predominantemente positiva y son altamente apreciados por la audiencia que participa en la caja de comentarios.

## Licencia

Licencia MIT
