import streamlit as st
from conexion import cargar_datos
from indicadores_01 import *        #importa todas las funciones
from graficos_01 import *


df = cargar_datos()       #Utilizando la función que nos devuelve el dataframe (df)

# CONFIGURACION DASHBOARD CON STREAMLIT
#______________________________________

st.set_page_config(page_title="Wigo Motors",
                    layout="wide")      # Configuración de la pestaña / tamaño y ajuste de pantalla

st.title("WIGO MOTORS S.A.C.")          # Titulo Principal
st.subheader("Buscador Comercial ") # Subtítulo

st.sidebar.header("Buscador")
tipo_busqueda = st.sidebar.selectbox("Seleccione tipo de busqueda", ["Marca", "Asesor comercial", "Sede"])    

df_filtrado = df.copy()     #Haciendo una copia del Dataframe   


#FILTRADO POR MARCA:

if tipo_busqueda == "Marca":
    valor = st.sidebar.selectbox("Seleccionar marca", df["marca"].unique()) #Mostrar las marcas disponibles y si repetir
    df_filtrado = df[df["marca"] == valor]      #Filtrar búsqueda por marca

elif tipo_busqueda == "Asesor comercial":
    valor = st.sidebar.selectbox("Seleccionar asesor", df["asesor_comercial"].unique()) #Mostrar las marcas disponibles y si repetir
    df_filtrado = df[df["asesor_comercial"] == valor]      #Filtrar búsqueda por marca

elif tipo_busqueda == "Sede":
    valor = st.sidebar.selectbox("Seleccionar sede", df["tienda"].unique()) #Mostrar las marcas disponibles y si repetir
    df_filtrado = df[df["tienda"] == valor]      #Filtrar búsqueda por marca

#MOSTRAR RESULTADOS:

st.success(f"Registros encontrados: {len(df_filtrado)}")    #Mostrar la cantidad de filas encontradas (color verde)

st.dataframe(df_filtrado)

#INDICADORES GENERALES:

st.subheader("Indicadores")

c1,c2,c3,c4 = st.columns(4)     #Creando 4 columnas

c1.metric("Precio Total", f" S/{precio_total(df_filtrado):,.2f}")   #Calcular el Precio Total
c2.metric("Unidades Vendidas", f" {unidades_vendidas(df_filtrado)}")         #Calcular cantidad de unidades vendidas
c3.metric("Precio Promedio", f" S/{precio_promedio(df_filtrado):,.2f}") #Calcular precio promedio
c4.metric("Operaciones", operaciones(df_filtrado))                                  #Cantidad de registros

c5,c6,c7,c8 = st.columns(4)

c5.metric("Precio más alto", f" S/{precio_maximo(df_filtrado):,.2f}") #Calcular precio más alto
c6.metric("Precio más bajo", f" S/{precio_minimo(df_filtrado):,.2f}") #Calcular precio más bajo


#GRAFICOS - DASHBOARD

st.plotly_chart(grafico_ventas(df_filtrado))     #Mostrar gráfico en el Dashboard
st.plotly_chart(grafico_promedio(df_filtrado))