import streamlit as st
import re
from pathlib import Path

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Visor de Proyecto Interactivo",
    page_icon="📄",
    layout="wide"
)

# --- RUTAS A LOS ARCHIVOS ---
# Usamos pathlib para que funcione en cualquier sistema operativo (Windows, Mac, Linux)
CWD = Path.cwd()
PATH_CONTENIDO = CWD / "contenido"
PATH_ASSETS = CWD / "assets"

# Definimos las rutas a nuestros archivos markdown
WHOLE_MD = PATH_CONTENIDO / "0_whole_info.md"
PROYECTO_MD = PATH_CONTENIDO / "1_proyecto.md"
DATASET_MD = PATH_CONTENIDO / "2_dataset.md"
INFO_MD = PATH_CONTENIDO / "3_informacion.md"
DIAGRAMA_IMG = PATH_ASSETS / "diagrama_flujo.jpg"

# --- FUNCIÓN AUXILIAR PARA LEER EL CONTENIDO ---
def leer_contenido_seccion(filepath: Path, seccion: str) -> str:
    """
    Lee el contenido de una sección específica de un archivo Markdown.
    Las secciones están separadas por títulos de nivel 2 (##).
    """
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            # Leemos todo el contenido del archivo
            contenido_completo = file.read()
            
            # Usamos una expresión regular para encontrar el contenido de la sección.
            # Busca "## [Nombre de la sección]" y captura todo hasta el siguiente "##" o el final del archivo.
            # re.DOTALL (o s) hace que el "." coincida también con saltos de línea.
            patron = rf"##\s*{re.escape(seccion)}\s*\n(.*?)(?=\n##\s*|\Z)"
            coincidencia = re.search(patron, contenido_completo, re.IGNORECASE | re.DOTALL)
            
            if coincidencia:
                # Retornamos el primer grupo capturado, quitando espacios en blanco al inicio/final
                return coincidencia.group(1).strip()
            else:
                return f"**Error:** No se pudo encontrar la sección '{seccion}' en el archivo."
    except FileNotFoundError:
        return f"**Error:** No se encontró el archivo en la ruta: {filepath}"

# --- INTERFAZ DE USUARIO (UI) ---

st.title("📄 Tienda Aurelion")
st.title("Visor interactivo del proyecto / Sprint 1")
st.write("Utiliza el menú de la izquierda para navegar por las diferentes secciones del proyecto.")

# Creamos la barra lateral para la navegación
st.sidebar.header("Menú de Navegación")

# Diccionario para mapear opciones del menú a los archivos y secciones
# Esto hace el código más limpio y fácil de mantener
opciones_principales = {
    "Tema": (WHOLE_MD, "Tema"),
    "Problema": (WHOLE_MD, "Problema"),
    "Solución": (WHOLE_MD, "Solución"),
    "Dataset": "submenu", # Marcador para un submenú
    "Información": "submenu", # Marcador para un submenú
    "Instrucciones": (WHOLE_MD, "Instrucciones")
}

# Creamos el selector principal en la barra lateral
opcion_elegida = st.sidebar.selectbox(
    "Selecciona una sección:",
    options=list(opciones_principales.keys())
)

# --- LÓGICA PARA MOSTRAR CONTENIDO ---

valor = opciones_principales[opcion_elegida]

# Si la opción no es un submenú, muestra el contenido directamente
if valor != "submenu":
    archivo, seccion = valor
    st.header(f"📌 {seccion}")
    contenido = leer_contenido_seccion(archivo, seccion)
    st.markdown(contenido)

# Lógica para el submenú de "Dataset"
elif opcion_elegida == "Dataset":
    st.header("📊 Información del Dataset")
    opciones_dataset = ["Fuente", "Definición", "Estructura", "Tipo de datos y escala"]
    sub_opcion = st.selectbox("Elige qué deseas saber sobre el dataset:", options=opciones_dataset)
    
    contenido = leer_contenido_seccion(WHOLE_MD, sub_opcion)
    st.markdown(contenido)

# Lógica para el submenú de "Información"
elif opcion_elegida == "Información":
    st.header("⚙️ Información del Programa")
    opciones_info = ["Pseudocódigo", "Diagrama", "Programa en Python", "Sugerencias y mejoras aplicadas con Copilot"]
    sub_opcion = st.selectbox("Elige qué información del programa deseas ver:", options=opciones_info)

    if sub_opcion != "Diagrama":
        contenido = leer_contenido_seccion(WHOLE_MD, sub_opcion)
        st.markdown(contenido)
    else:
        # Mostramos la sección de texto y la imagen del diagrama
        st.subheader("Diagrama del programa")
        if DIAGRAMA_IMG.exists():
            st.image(str(DIAGRAMA_IMG), caption="Diagrama de flujo del programa.")
        else:
            st.error(f"No se encontró la imagen del diagrama en: {DIAGRAMA_IMG}")