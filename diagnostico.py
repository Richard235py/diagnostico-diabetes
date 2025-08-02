"""
Autor: Richard Anderson Torreblanca
Link Google Colab
    https://colab.research.google.com/drive/1DROmLdaGpeD9T_VmwRDIk8kj80roeQN1
"""

!pip install streamlit pyngrok scikit-learn pandas matplotlib graphviz

import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn import tree
import matplotlib.pyplot as plt
import time

# 1. Se prepara el dataset
@st.cache_data
def cargar_datos():
  url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
  columnas = ["Embarazos", "Glucosa", "Presion", "Grosor", "Insulina", "IMC", "DiabetesPedigree", "Edad", "Resultado"]
  df = pd.read_csv(url, names=columnas)
  # Limpieza de datos
  df = df[(df["Glucosa"] != 0) & (df["Presion"] != 0) & (df["IMC"] != 0)]
  return df

df = cargar_datos()

# 2. Separar datos y entrenar el modelo
X = df.drop("Resultado", axis=1)
y = df["Resultado"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

@st.cache_resource
def entrenar_modelo(X_train, y_train):
  modelo = DecisionTreeClassifier(criterion="entropy", max_depth=4)
  modelo.fit(X_train, y_train)
  return modelo

modelo = entrenar_modelo(X_train, y_train)
accuracy = accuracy_score(y_test, modelo.predict(X_test))

# 3. La interfaz web con streamlit
st.markdown("<h1 style='text-align: center; color: teal;'>Diagnóstico de Diabetes con Árbol de Decisión - Grupo 4</h1>", unsafe_allow_html=True)
st.markdown("---")

# Botón para mostrar el árbol de decisión
st.subheader("Visualización del Modelo")
st.write("Si deseas ver el árbol de decisión, presiona el botón a continuación.")
if st.button("📊 Mostrar árbol de decisión"):
  fig, ax = plt.subplots(figsize=(15, 7)) 
  tree.plot_tree(modelo, feature_names=X.columns, class_names=["No Diabetes", "Diabetes"], filled=True, rounded=True, ax=ax) # Pass axes to plot_tree
  st.pyplot(fig)

st.markdown("---")

# 4. Formulario de entrada de datos del paciente
st.subheader("Datos del Paciente para Predicción")
st.markdown("Ingrese los datos del paciente para predecir si podría tener diabetes.")

col1, col2 = st.columns(2)

with col1:
  embarazos = st.number_input("Número de embarazos", min_value=0, max_value=20, value=1)
  glucosa = st.slider("Nivel de glucosa [mg/dL]", 40, 200, 100)
  presion = st.slider("Presión arterial [mmHg]", 40, 150, 70)
  grosor = st.slider("Grosor de la piel [mm]", 7, 100, 20)

with col2:
  insulina = st.slider("Nivel de insulina [µU/mL]", 14, 850, 80)
  imc = st.slider("IMC (Índice de Masa Corporal) [kg/m²]", 18.0, 70.0, 25.0)
  pedigree = st.slider("Función de Pedigrí de Diabetes (DPF)", 0.0, 3.0, 0.5)
  edad = st.slider("Edad [años]", 21, 100, 30)


# 5. Predicción y visualización del resultado
if st.button("🔍 Predecir Diagnóstico"):
  entrada = [[embarazos, glucosa, presion, grosor, insulina, imc, pedigree, edad]]
  prediccion = modelo.predict(entrada)

  st.subheader("Resultado del diagnóstico:")

  if prediccion[0] == 1:
    st.error("⚠️ Posible diagnóstico de Diabetes")
  else:
    st.success("✅ No se detecta Diabetes")

  st.caption(f"Precisión del modelo: {accuracy:.2%}")

from pyngrok import ngrok
import time
import os

# Get the notebook path
notebook_path = os.path.abspath('.')

# Write the Streamlit app code to a file
streamlit_code = """
import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn import tree
import matplotlib.pyplot as plt
import time

# 1. Cargar y preparar el dataset
@st.cache_data
def cargar_datos():
  url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
  columnas = ["Embarazos", "Glucosa", "Presion", "Grosor", "Insulina", "IMC", "DiabetesPedigree", "Edad", "Resultado"]
  df = pd.read_csv(url, names=columnas)
  # Limpieza de datos
  df = df[(df["Glucosa"] != 0) & (df["Presion"] != 0) & (df["IMC"] != 0)]
  return df

df = cargar_datos()

# 2. Separar datos y entrenar el modelo
X = df.drop("Resultado", axis=1)
y = df["Resultado"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

@st.cache_resource
def entrenar_modelo(X_train, y_train):
  modelo = DecisionTreeClassifier(criterion="entropy", max_depth=4)
  modelo.fit(X_train, y_train)
  return modelo

modelo = entrenar_modelo(X_train, y_train)
accuracy = accuracy_score(y_test, modelo.predict(X_test))

# 3. Interfaz web con Streamlit
st.markdown("<h1 style='text-align: center; color: teal;'>Diagnóstico de Diabetes con Árbol de Decisión - Grupo 4</h1>", unsafe_allow_html=True)
st.markdown("---")

# Botón para mostrar el árbol de decisión
st.subheader("Visualización del Modelo")
st.write("Si deseas ver el árbol de decisión, presiona el botón a continuación.")
if st.button("📊 Mostrar árbol de decisión"):
  fig, ax = plt.subplots(figsize=(15, 7)) # Create figure and axes
  tree.plot_tree(modelo, feature_names=X.columns, class_names=["No Diabetes", "Diabetes"], filled=True, rounded=True, ax=ax) # Pass axes to plot_tree
  st.pyplot(fig)

st.markdown("---")

# 4. Formulario de entrada de datos del paciente
st.subheader("Datos del Paciente para Predicción")
st.markdown("Ingrese los datos del paciente para predecir si podría tener diabetes.")

col1, col2 = st.columns(2)

with col1:
  embarazos = st.number_input("Número de embarazos", min_value=0, max_value=20, value=1)
  glucosa = st.slider("Nivel de glucosa [mg/dL]", 40, 200, 100)
  presion = st.slider("Presión arterial [mmHg]", 40, 150, 70)
  grosor = st.slider("Grosor de la piel [mm]", 7, 100, 20)

with col2:
  insulina = st.slider("Nivel de insulina [µU/mL]", 14, 850, 80)
  imc = st.slider("IMC (Índice de Masa Corporal) [kg/m²]", 18.0, 70.0, 25.0)
  pedigree = st.slider("Función de Pedigrí de Diabetes (DPF)", 0.0, 3.0, 0.5)
  edad = st.slider("Edad [años]", 21, 100, 30)


# 5. Predicción y visualización del resultado
if st.button("🔍 Predecir Diagnóstico"):
  entrada = [[embarazos, glucosa, presion, grosor, insulina, imc, pedigree, edad]]
  prediccion = modelo.predict(entrada)

  st.subheader("Resultado del diagnóstico:")

  if prediccion[0] == 1:
    st.error("⚠️ Posible diagnóstico de Diabetes")
  else:
    st.success("✅ No se detecta Diabetes")

  st.caption(f"Precisión del modelo: {accuracy:.2%}")
"""

with open("main.py", "w") as f:
    f.write(streamlit_code)


# Configura tu token de autenticación de ngrok
ngrok.set_auth_token("2yzBRTa3yu544ELWWiCCltEFsBp_9qRNeY8HScbvBcUp25ga")

# Abre un túnel público al puerto 8501 de Streamlit
public_url = ngrok.connect(8501)
print(f"🔗 Tu aplicación está disponible aquí: {public_url}")

# Ejecuta la aplicación de Streamlit en segundo plano
!streamlit run main.py &

# Espera unos segundos para asegurarse de que Streamlit esté completamente cargado
time.sleep(5)

ngrok.kill()

from pyngrok import ngrok
import time
import os

# Write the Streamlit app code to a file
streamlit_code = """
import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn import tree
import matplotlib.pyplot as plt
import time

# 1. Cargar y preparar el dataset
@st.cache_data
def cargar_datos():
  url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
  columnas = ["Embarazos", "Glucosa", "Presion", "Grosor", "Insulina", "IMC", "DiabetesPedigree", "Edad", "Resultado"]
  df = pd.read_csv(url, names=columnas)
  # Limpieza de datos
  df = df[(df["Glucosa"] != 0) & (df["Presion"] != 0) & (df["IMC"] != 0)]
  return df

df = cargar_datos()

# 2. Separar datos y entrenar el modelo
X = df.drop("Resultado", axis=1)
y = df["Resultado"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

@st.cache_resource
def entrenar_modelo(X_train, y_train):
  modelo = DecisionTreeClassifier(criterion="entropy", max_depth=4)
  modelo.fit(X_train, y_train)
  return modelo

modelo = entrenar_modelo(X_train, y_train)
accuracy = accuracy_score(y_test, modelo.predict(X_test))

# 3. Interfaz web con Streamlit
st.markdown("<h1 style='text-align: center; color: teal;'>Diagnóstico de Diabetes con Árbol de Decisión - Grupo 4</h1>", unsafe_allow_html=True)
st.markdown("---")

# Botón para mostrar el árbol de decisión
st.subheader("Visualización del Modelo")
st.write("Si deseas ver el árbol de decisión, presiona el botón a continuación.")
if st.button("📊 Mostrar árbol de decisión"):
  fig, ax = plt.subplots(figsize=(15, 7)) # Create figure and axes
  tree.plot_tree(modelo, feature_names=X.columns, class_names=["No Diabetes", "Diabetes"], filled=True, rounded=True, ax=ax) # Pass axes to plot_tree
  st.pyplot(fig)

st.markdown("---")

# 4. Formulario de entrada de datos del paciente
st.subheader("Datos del Paciente para Predicción")
st.markdown("Ingrese los datos del paciente para predecir si podría tener diabetes.")

col1, col2 = st.columns(2)

with col1:
  embarazos = st.number_input("Número de embarazos", min_value=0, max_value=20, value=1)
  glucosa = st.slider("Nivel de glucosa [mg/dL]", 40, 200, 100)
  presion = st.slider("Presión arterial [mmHg]", 40, 150, 70)
  grosor = st.slider("Grosor de la piel [mm]", 7, 100, 20)

with col2:
  insulina = st.slider("Nivel de insulina [µU/mL]", 14, 850, 80)
  imc = st.slider("IMC (Índice de Masa Corporal) [kg/m²]", 18.0, 70.0, 25.0)
  pedigree = st.slider("Función de Pedigrí de Diabetes (DPF)", 0.0, 3.0, 0.5)
  edad = st.slider("Edad [años]", 21, 100, 30)


# 5. Predicción y visualización del resultado
if st.button("🔍 Predecir Diagnóstico"):
  entrada = [[embarazos, glucosa, presion, grosor, insulina, imc, pedigree, edad]]
  prediccion = modelo.predict(entrada)

  st.subheader("Resultado del diagnóstico:")

  if prediccion[0] == 1:
    st.error("⚠️ Posible diagnóstico de Diabetes")
  else:
    st.success("✅ No se detecta Diabetes")

  st.caption(f"Precisión del modelo: {accuracy:.2%}")
"""

with open("main.py", "w") as f:
    f.write(streamlit_code)

# Configura tu token de autenticación de ngrok
ngrok.set_auth_token("2yzBRTa3yu544ELWWiCCltEFsBp_9qRNeY8HScbvBcUp25ga")

# Abre un túnel público al puerto 8501 de Streamlit
public_url = ngrok.connect(8501)
print(f"🔗 Tu aplicación está disponible aquí: {public_url}")

# Execute the Streamlit app in the background
!streamlit run main.py &

# Wait a few seconds for Streamlit to fully load
time.sleep(5)