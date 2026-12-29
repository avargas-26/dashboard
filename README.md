# Consumo cultural y digital

Dashboards en Python (Streamlit y Plotly) del Máster Universitario en
Sociedad Digital, asignatura "Consumo, ocio y cultura en los contextos
digitales".

## Contenido
- **Música:** elección propia frente a recomendación, tipo de contenido,
  reparto por participante y evolución diaria.
- **Aplicaciones móviles:** tiempo por categoría, medias diarias,
  variabilidad y días de la semana.

## Archivos
| Archivo | Descripción |
|---|---|
| `app.py` | Dashboard interactivo |
| `musica.csv` | Registros de escucha |
| `movil.csv` | Registros de uso de aplicaciones |
| `requirements.txt` | Librerías necesarias |

## Cómo ejecutarlo (Mac/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Datos y limitaciones
- Cuatro participantes anonimizados (P1 a P4), registros de
  noviembre y diciembre de 2026.
- Cada persona registró de forma distinta, por lo que las comparaciones
  deben interpretarse con cautela.
- "Mixto" agrupa las escuchas que combinan elección y algoritmo.
- "Lectura" solo aparece en un registro y "Juegos" en otro.
- En las medias por categoría, lo no anotado en un día registrado cuenta como 0.
