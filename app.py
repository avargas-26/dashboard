import pandas as pd, plotly.express as px, streamlit as st

st.set_page_config(page_title="Consumo digital", layout="wide")
DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
COLORES = {"Elección": "#2a9d8f", "Recomendación": "#e76f51", "Mixto": "#e9c46a"}

def cargar(nombre):
    df = pd.read_csv(f"{nombre}.csv", parse_dates=["fecha"])
    df["dia"] = df.fecha.dt.dayofweek.map(dict(enumerate(DIAS)))
    return df

musica, movil = cargar("musica"), cargar("movil")
vista = st.sidebar.radio("Dashboard", ["Música", "Aplicaciones móviles"])
quien = st.sidebar.multiselect("Participantes", ["P1", "P2", "P3", "P4"], ["P1", "P2", "P3", "P4"])
df = musica if vista == "Música" else movil
df = df[df.participante.isin(quien)]
if df.empty:
    st.warning("No hay datos con estos filtros."); st.stop()

def ver(fig, col=st):
    col.plotly_chart(fig)

st.title(vista)
a, b, c = st.columns(3)
a.metric("Horas registradas", f"{df.minutos.sum()/60:.1f}")
b.metric("Media diaria por persona (min)", f"{df.groupby(['participante','fecha']).minutos.sum().mean():.0f}")

if vista == "Música":
    total = df.groupby("grupo").minutos.sum()
    c.metric("% recomendación", f"{100*total.get('Recomendación',0)/total.sum():.0f} %")
    x, y = st.columns(2)
    ver(px.pie(df, names="grupo", values="minutos", color="grupo", color_discrete_map=COLORES,
               hole=.5, title="Elección vs. recomendación"), x)
    g = df.groupby(["tipo", "grupo"]).minutos.sum().reset_index()
    ver(px.bar(g, x="tipo", y="minutos", color="grupo", color_discrete_map=COLORES,
               title="Tipo de contenido"), y)
    g = df.groupby(["participante", "grupo"]).minutos.sum().reset_index()
    g["%"] = 100 * g.minutos / g.groupby("participante").minutos.transform("sum")
    ver(px.bar(g, x="participante", y="%", color="grupo", color_discrete_map=COLORES,
               title="Reparto por participante (%)"), x)
    g = df.groupby(["fecha", "grupo"]).minutos.sum().reset_index()
    ver(px.bar(g, x="fecha", y="minutos", color="grupo", color_discrete_map=COLORES,
               title="Evolución diaria"), y)
else:
    # Días registrados por cada persona; una categoría sin anotar ese día cuenta como 0
    diario = df.pivot_table(index=["participante", "fecha"], columns="categoria",
                            values="minutos", aggfunc="sum", fill_value=0)
    media = diario.mean().sort_values()
    c.metric("Categoría principal", media.idxmax())
    x, y = st.columns(2)
    ver(px.bar(x=media.values, y=media.index, orientation="h", title="Media diaria por categoría",
               labels={"x": "minutos", "y": ""}), x)
    ver(px.pie(df, names="categoria", values="minutos", hole=.5, title="Reparto del tiempo"), y)
    por_persona = diario.groupby("participante").mean().reset_index().melt("participante", value_name="minutos")
    ver(px.bar(por_persona, x="participante", y="minutos", color="categoria",
               title="Media diaria por participante"), x)
    ver(px.box(df.groupby(["participante", "fecha", "categoria"]).minutos.sum().reset_index(),
               x="categoria", y="minutos", title="Variabilidad (solo días con uso)"), y)
    sem = diario.reset_index()
    sem["dia"] = sem.fecha.dt.dayofweek.map(dict(enumerate(DIAS)))
    mapa = sem.groupby("dia")[list(diario.columns)].mean().reindex(DIAS)
    ver(px.imshow(mapa.T, text_auto=".0f", aspect="auto", title="Media de minutos por día de la semana"))

with st.expander("Ver datos"):
    st.dataframe(df)
