# Proyecto Ciencias de Datos: 🛒 Tienda Aurelion

#SPRINT 1

## Tema
El presente proyecto se centra en el análisis de datos y la generación de insights significativos de la "Tienda Aurelion", una tienda ficticia que busca optimizar su gestión comercial mediante el uso de herramientas de ciencia de datos e inteligencia artificial.


## Problema
Si bien la tienda lleva un registro de los clientes, los productos y las transacciones realizadas, enfrenta el reto de identificar patrones de compra, productos más vendidos, clientes frecuentes, cestas de compra y proyectar ventas futuras que le permita disponer de inventarios suficiente y mejorar la  toma de decisiones estratégicas, promociones, nuevas tiendas, entre otras. Sin un análisis adecuado, la toma de decisiones puede ser ineficiente y poco informada al tiempo de perder oportunidades de negocio.



##	Objetivo
Construir un proceso end to end en ciencia de datos y de inteligencia artificial que permita identificar patrones de consumo, perfiles de clientes y ventas asi como la optimización del inventario y la toma de decisiones de la tienda.

## Alcance

El proyecto contemplará los pasos de una solución en ciencia de datos e inteligencia artificial que parten desde el conocimiento de la idea de negocio, pasando por la ingenieria de factores, el analisis exploratorio de datos, la construcción y elección del mejor modelo predictivo, hasta la construcción de un dashboard interactivo que muestre los principales KPIs de la solución.

## Solución

Se propone el desarrollo de una solución analítica que utilice técnicas de machine learning para:
- Analizar y visualizar los datos históricos de ventas, productos y clientes.
- Identificar tendencias y oportunidades de mejora.
- Predecir ventas futuras mediante modelos de aprendizaje automático (por ejemplo, regresión, series de tiempo o modelos supervisados).
- Construcción de un dashboard interactivo con principales KPIs.

Este documento guía paso a paso el proceso de análisis, modelado y simulación, facilitando la toma de decisiones basada en datos y modelos predictivos.


# Fuentes de datos

## Definición

Los datos provienen de un conjunto de 4 archivos en formato Excel, que simulan una base de datos comercial con información de clientes, productos y transacciones de venta durante el año 2024. Los archivos en cuestión son:
- *clientes.xlsx* : Maestro de clientes
- *productos.xlsx* : Maestro de productos
- *ventas.xlsx* : Transacciones realizadas por los clientes
- *detalle_ventas.xlsx* : Detalle de las transacciones realizadas

## Estructura

La estructura y volumetría de las tablas es la siguiente:

- *Clientes* : Contiene 100 registros y 5 variables tales como el identificador del cliente, su nombre, correo electrónico, ciudad y fecha de alta.

- *Productos* : Contiene 100 registros y 4 variables que describen el identificador, nombre, categoría y precio unitario.

- *Ventas* : Contiene 120 registros con información de las transacciones, fecha, cliente asociado y medio de pago.

- *Detalle_ventas* : Tiene un tamaño de 320 registros y guarda los productos vendidos en cada operación, indicando cantidad, precio unitario e importe total.

## Tipo de datos y escala

🧑‍🤝‍🧑 Tabla: `clientes`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_cliente      | Entero (`int64`) | Nominal       | Identificador único del cliente. |
| nombre_cliente  | Texto (`object`) | Nominal       | Nombre completo del cliente. |
| email           | Texto (`object`) | Nominal       | Correo electrónico del cliente. |
| ciudad          | Texto (`object`) | Nominal       | Ciudad de residencia del cliente. |
| fecha_alta      | Fecha (`datetime64`) | Intervalo  | Fecha en la que el cliente se registró. |

---

📦 Tabla: `productos`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_producto     | Entero (`int64`) | Nominal       | Identificador único del producto. |
| nombre_producto | Texto (`object`) | Nominal       | Nombre del producto. |
| categoria       | Texto (`object`) | Nominal       | Categoría o tipo de producto. |
| precio_unitario | Numérico (`int64`) | Razón        | Precio individual del producto. |

---

🧾 Tabla: `ventas`

| Campo           | Tipo de dato     | Escala       | Descripción |
|-----------------|------------------|---------------|--------------|
| id_venta        | Entero (`int64`) | Nominal       | Identificador único de la venta. |
| fecha           | Fecha (`datetime64`) | Intervalo  | Fecha en la que se realizó la venta. |
| id_cliente      | Entero (`int64`) | Nominal (llave foránea) | Identificador del cliente asociado a la venta. |
| nombre_cliente  | Texto (`object`) | Nominal       | Nombre del cliente que realizó la compra. |
| email           | Texto (`object`) | Nominal       | Correo del cliente asociado a la venta. |
| medio_pago      | Texto (`object`) | Nominal       | Medio de pago utilizado (tarjeta, transferencia, etc.). |

---

🧾 Tabla: `detalle_ventas`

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

## Pseudocódigo

```
Algoritmo Visor_Proyecto_Interactivo
	Definir opcion_elegida, sub_opcion, seccion, contenido Como Cadena
	Escribir '# Tienda Aurelion'
	Escribir 'Visor interactivo del proyecto / Sprint 1'
	Escribir 'Utiliza el menú para navegar por las secciones del proyecto'
	Escribir ''
	Repetir
		Escribir '===== MENÚ PRINCIPAL ====='
		Escribir '1. Tema'
		Escribir '2. Problema'
		Escribir '3. Solución'
		Escribir '4. Dataset'
		Escribir '5. Información'
		Escribir '0. Salir'
		Escribir 'Seleccione una opción:'
		Leer opcion_elegida
		Según opcion_elegida Hacer
			1:
				seccion <- 'Tema'
				Mostrar_Seccion('1_proyecto.md',seccion)
			2:
				seccion <- 'Problema'
				Mostrar_Seccion('1_proyecto.md',seccion)
			3:
				seccion <- 'Solución'
				Mostrar_Seccion('1_proyecto.md',seccion)
			4:
				Menu_Dataset()
			5:
				Menu_Informacion()
			0:
				Escribir 'Saliendo del visor...'
			De Otro Modo:
				Escribir 'Opción inválida. Intente nuevamente.'
		FinSegún
	Hasta Que opcion_elegida='0'
FinAlgoritmo

Función Mostrar_Seccion(archivo,seccion)
	Escribir ''
	Escribir '== '+seccion+' =='
	Escribir 'Mostrando contenido de '+archivo
	Escribir '(Simulación: contenido cargado correctamente)'
	Escribir ''
FinFunción

Función Menu_Dataset
	Definir sub_opcion, seccion Como Cadena
	Escribir ''
	Escribir '?? Información del Dataset'
	Escribir '1. Fuente'
	Escribir '2. Definición'
	Escribir '3. Estructura'
	Escribir '4. Tipos y escala de las variables'
	Escribir 'Seleccione una opción:'
	Leer sub_opcion
	Según sub_opcion Hacer
		1:
			seccion <- 'Fuente'
		2:
			seccion <- 'Definición'
		3:
			seccion <- 'Estructura'
		4:
			seccion <- 'Tipos y escala de las variables'
		De Otro Modo:
			Escribir 'Opción no válida'
	FinSegún
	Mostrar_Seccion('2_dataset.md',seccion)
FinFunción

Función Menu_Informacion
	Definir sub_opcion, seccion Como Cadena
	Escribir ''
	Escribir '?? Información del Programa'
	Escribir '1. Pasos'
	Escribir '2. Pseudocódigo'
	Escribir '3. Diagrama'
	Escribir 'Seleccione una opción:'
	Leer sub_opcion
	Según sub_opcion Hacer
		1:
			seccion <- 'Pasos'
			Mostrar_Seccion('3_informacion.md',seccion)
		2:
			seccion <- 'Pseudocódigo'
			Mostrar_Seccion('3_informacion.md',seccion)
		3:
			Escribir 'Mostrando diagrama de flujo (imagen simulada).'
		De Otro Modo:
			Escribir 'Opción no válida'
	FinSegún
FinFunción
```


## Digrama de flujo

![Descripción de la imagen](../assets/diagrama_flujo.jpg)

## Programa en Python


```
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
```


## Sugerencias y mejoras aplicadas con Copilot



# Qué ya funciona (mantener)

- Estructura de entrega: Markdown + README + PDF + CLI Python + Streamlit (visor) + placeholders Trello/Jira.
- Modelo de datos: joins entre ventas, detalle_ventas, productos, clientes; cálculo de importe.
- KPIs base: ventas totales, tickets, ítems, ticket promedio, ítems por ticket.
- Documentación técnica: pseudocódigo, flujo, diagrama y secciones por clase (Tema/Problema/Solución/Dataset/Info).
- Automatización mínima: script CLI con menú + visor Streamlit con descargas y cacheo de lectura.

# ⚠️ Qué NO funcionaría (evitar por ahora)

- Modelos predictivos con pocos datos/limpieza incompleta (riesgo de ruido y conclusiones erróneas).
- Hardcodear rutas/credenciales (rompe portabilidad y colaboración).
- Cambiar seaborn por requerimiento de demo con matplotlib (ajustarse a lineamientos).
- Dashboard sin narrativa (gráficos sueltos sin “story” no suman valor).
- Scope creep: sumar nuevas fuentes o KPIs no priorizados antes de cerrar Sprint 1.

# 🚀 Mejoras rápidas (impacto alto, esfuerzo bajo)

- Calidad de datos
- Normalizar fechas (YYYY-MM-DD) y categorías (trim/lower).
- Verificar importe = cantidad * precio_unitario si viene vacío.
- Deduplicar clientes por email y estandarizar medio_pago (mapa único).
- Diccionario de datos (1 página): campo, tipo, escala, ejemplo, regla de negocio.
- KPIs accionables
- % top 20/80 por producto/categoría.
- Ventas por medio de pago y por ciudad (top 5).
- Tendencia mensual: ↑/↓ vs mes anterior (simple delta).
- Repositorio reproducible
- requirements.txt + instrucciones “1-2-3” en README.
- Evitar subir Excel pesado; usar /data y .gitignore.
- Gestión
- Tablero con 3 listas: To do / Doing / Done.
- Tickets: “Limpieza fechas”, “Normalizar medios”, “Diccionario de datos”, “KPIs 80/20”.

# 🧪 Qué probar vs. qué descartar

- Probar (Sí)
- Segmentación por categoría y ciudad para campañas.
- Paquetes de productos complementarios (subir ticket promedio).
- Corte por medio de pago para promos (fee/bonificaciones).
- Descartar (No)
- Clustering de clientes sin suficientes variables de comportamiento.
- Métricas complejas (RFM/DAX avanzado) antes de cerrar limpieza + KPIs base.

# 📊 Entregable de visualización (mínimo viable)

- 3 gráficos:
- Líneas: ventas por mes (con delta).
- Barras: top 5 categorías.
- Barras: ventas por medio de pago.
- Un resumen ejecutivo (5 bullets) con decisiones sugeridas.

# 🧱 Riesgos y mitigaciones

- Datos inconsistentes → validaciones (tipos, nulos, rangos) y logs simples.
- Dependencias rotas → requirements.txt y versión de Python en README.
- Desalineación equipo → tickets pequeños con definición de “hecho” (DoD).

# 🎯 Foco inmediato antes de cerrar Sprint 1

- Terminar limpieza mínima: fechas, categorías, medios, importe.
- Publicar KPIs y 3 visuales base con narrativa.
- Subir README + PDF + Markdown finales y enlazar Trello/Jira.
- Dejar backlog del Sprint 2 (estadística descriptiva + correlaciones + Power BI).


## Instrucciones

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

