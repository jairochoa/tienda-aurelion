# Proyecto Ciencias de Datos: 🛒 Tienda Aurelion

#SPRINT 1

## Tema:
El presente proyecto se centra en el análisis de datos y la generación de insights significativos de la "Tienda Aurelion", una tienda ficticia que busca optimizar su gestión comercial mediante el uso de herramientas de ciencia de datos e inteligencia artificial.


## Problema:
Si bien la tienda lleva un registro de los clientes, los productos y las transacciones realizadas, enfrenta el reto de identificar patrones de compra, productos más vendidos, clientes frecuentes, cestas de compra y proyectar ventas futuras que le permita disponer de inventarios suficiente y mejorar la  toma de decisiones estratégicas, promociones, nuevas tiendas, entre otras. Sin un análisis adecuado, la toma de decisiones puede ser ineficiente y poco informada al tiempo de perder oportunidades de negocio.



###	Objetivo:
Construir un proceso end to end en ciencia de datos y de inteligencia artificial que permita identificar patrones de consumo, perfiles de clientes y ventas asi como la optimización del inventario y la toma de decisiones de la tienda.

## Alcance

El proyecto contemplará los pasos de una solución en ciencia de datos e inteligencia artificial que parten desde el conocimiento de la idea de negocio, pasando por la ingenieria de factores, el analisis exploratorio de datos, la construcción y elección del mejor modelo predictivo, hasta la construcción de un dashboard interactivo que muestre los principales KPIs de la solución.

## Solución:
Se propone el desarrollo de una solución analítica que utilice técnicas de machine learning para:
- Analizar y visualizar los datos históricos de ventas, productos y clientes.
- Identificar tendencias y oportunidades de mejora.
- Predecir ventas futuras mediante modelos de aprendizaje automático (por ejemplo, regresión, series de tiempo o modelos supervisados).
- Construcción de un dashboard interactivo con principales KPIs.

Este documento guía paso a paso el proceso de análisis, modelado y simulación, facilitando la toma de decisiones basada en datos y modelos predictivos.


# Fuentes de datos

## Definición:
Los datos provienen de un conjunto de 4 archivos en formato Excel, que simulan una base de datos comercial con información de clientes, productos y transacciones de venta durante el año 2024. Los archivos en cuestión son:
- *clientes.xlsx* : Maestro de clientes
- *productos.xlsx* : Maestro de productos
- *ventas.xlsx* : Transacciones realizadas por los clientes
- *detalle_ventas.xlsx* : Detalle de las transacciones realizadas

## Estructura:

La estructura y volumetría de las tablas es la siguiente:

- *Clientes* : Contiene 100 registros y 5 variables tales como el identificador del cliente, su nombre, correo electrónico, ciudad y fecha de alta.

- *Productos* : Contiene 100 registros y 4 variables que describen el identificador, nombre, categoría y precio unitario.

- *Ventas* : Contiene 120 registros con información de las transacciones, fecha, cliente asociado y medio de pago.

- *Detalle_ventas* : Tiene un tamaño de 320 registros y guarda los productos vendidos en cada operación, indicando cantidad, precio unitario e importe total.

## Tipo de datos y escala:

### 🧑‍🤝‍🧑 Tabla: `clientes`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_cliente      | Entero (`int64`) | Nominal       | Identificador único del cliente. |
| nombre_cliente  | Texto (`object`) | Nominal       | Nombre completo del cliente. |
| email           | Texto (`object`) | Nominal       | Correo electrónico del cliente. |
| ciudad          | Texto (`object`) | Nominal       | Ciudad de residencia del cliente. |
| fecha_alta      | Fecha (`datetime64`) | Intervalo  | Fecha en la que el cliente se registró. |

---

### 📦 Tabla: `productos`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_producto     | Entero (`int64`) | Nominal       | Identificador único del producto. |
| nombre_producto | Texto (`object`) | Nominal       | Nombre del producto. |
| categoria       | Texto (`object`) | Nominal       | Categoría o tipo de producto. |
| precio_unitario | Numérico (`int64`) | Razón        | Precio individual del producto. |

---

### 🧾 Tabla: `ventas`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_venta        | Entero (`int64`) | Nominal       | Identificador único de la venta. |
| fecha           | Fecha (`datetime64`) | Intervalo  | Fecha en la que se realizó la venta. |
| id_cliente      | Entero (`int64`) | Nominal (llave foránea) | Identificador del cliente asociado a la venta. |
| nombre_cliente  | Texto (`object`) | Nominal       | Nombre del cliente que realizó la compra. |
| email           | Texto (`object`) | Nominal       | Correo del cliente asociado a la venta. |
| medio_pago      | Texto (`object`) | Nominal       | Medio de pago utilizado (tarjeta, transferencia, etc.). |

---

### 🧾 Tabla: `detalle_ventas`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_venta        | Entero (`int64`) | Nominal (llave foránea) | Identificador de la venta asociada. |
| id_producto     | Entero (`int64`) | Nominal (llave foránea) | Identificador del producto vendido. |
| nombre_producto | Texto (`object`) | Nominal       | Nombre del producto vendido. |
| cantidad        | Entero (`int64`) | Razón         | Cantidad de unidades vendidas. |
| precio_unitario | Numérico (`int64`) | Razón        | Precio unitario del producto en esa venta. |
| importe         | Numérico (`int64`) | Razón        | Total de la venta (precio_unitario × cantidad). |

---


# Pseudocódigo

## Pseudocódigo:
Falta: Agregar pseudocódigo del programa. @Damián, anoche vimos que es el pseudocódigo del programa en python y no del flujo del proyecto.

## Digrama de flujo:
Falta: Diagrama de flujo del programa

# Programa en Python


```python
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
PROYECTO_MD = PATH_CONTENIDO / "1_proyecto.md"
DATASET_MD = PATH_CONTENIDO / "2_dataset.md"
INFO_MD = PATH_CONTENIDO / "3_informacion.md"
DIAGRAMA_IMG = PATH_ASSETS / "diagrama_flujo.png"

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
st.title("Visor interacctivo del proyecto / Sprint 1")
st.write("Utiliza el menú de la izquierda para navegar por las diferentes secciones del proyecto.")

# Creamos la barra lateral para la navegación
st.sidebar.header("Menú de Navegación")

# Diccionario para mapear opciones del menú a los archivos y secciones
# Esto hace el código más limpio y fácil de mantener
opciones_principales = {
    "Tema": (PROYECTO_MD, "Tema"),
    "Problema": (PROYECTO_MD, "Problema"),
    "Solución": (PROYECTO_MD, "Solución"),
    "Dataset": "submenu", # Marcador para un submenú
    "Información": "submenu" # Marcador para un submenú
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
    opciones_dataset = ["Fuente", "Definición", "Estructura", "Tipos y escala de las variables"]
    sub_opcion = st.selectbox("Elige qué deseas saber sobre el dataset:", options=opciones_dataset)

    contenido = leer_contenido_seccion(DATASET_MD, sub_opcion)
    st.markdown(contenido)

# Lógica para el submenú de "Información"
elif opcion_elegida == "Información":
    st.header("⚙️ Información del Programa")
    opciones_info = ["Pasos", "Pseudocódigo", "Diagrama"]
    sub_opcion = st.selectbox("Elige qué información del programa deseas ver:", options=opciones_info)

    if sub_opcion != "Diagrama":
        contenido = leer_contenido_seccion(INFO_MD, sub_opcion)
        st.markdown(contenido)
    else:
        # Mostramos la sección de texto y la imagen del diagrama
        st.subheader("Diagrama del programa")
        if DIAGRAMA_IMG.exists():
            st.image(str(DIAGRAMA_IMG), caption="Diagrama de flujo del programa.")
        else:
            st.error(f"No se encontró la imagen del diagrama en: {DIAGRAMA_IMG}")
```

# Anexo:

## Instrucciones:

Este archivo muestra los elementos de documentación esenciales del proyecto y, a la vez, es insumo importante para la visualización del texto en el programa interactivo en python que acompaña los entregables de este primer sprint. Dicho programa se construyó en VSCode y, mediante la libreria _streamlit_, es posible visualizar la documentación en un servicio web local.

Para poder ejecutar el proyecto en local siga los siguientes pasos:

1. Copie el directorio del proyecto en la ruta mas apropiada en su PC.
2. Abra el directorio en VSCode.
3. Abra una pestaña de la terminal usando la combinación _Ctrl + ñ_
4. En la terminal instale un entorno virtual en la raíz del proyecto mediante el siguiente comando: ``` python -m venv .venv ```
5. Una vez creado el entorno virtual activelo desde la terminal mediante la instrucción ```.venv\Scripts\activate```
6. Instale las dependencias ejecutando el comando: ``` pip install -r requirements.txt ```
7. Al finalizar la instalación de las librerias, ejecute el programa de python en la terminal mediante el comando: ```streamlit run app.py```
8. Luego en la salida de la terminal haga _Ctrl + click_ en la url del localhost donde corre la aplicación de streamlit. Esto abrirá una ventana del navegador donde podrá navegar por las secciones de este documento.

