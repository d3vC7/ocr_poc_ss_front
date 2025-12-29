import streamlit as st
import requests
import os

# Define the API endpoint URL
# If the API is running locally on port 5000
API_URL = "http://127.0.0.1:8000/files" 

st.title("File Uploader to API")

uploaded_file = st.file_uploader("Choose a file...", type=["pdf"])

if uploaded_file is not None:
    st.write(f"Selected file: {uploaded_file.name}")
    
    if st.button("Upload File to API"):
        # Prepare the files dictionary for the requests.post call
        # 'file' is the key expected by the Flask API below
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
        
        try:
            # Send the POST request to the API
            response = requests.post(API_URL, files=files)
            
            if response.status_code == 200:
                st.success("File successfully uploaded to the API!")
                st.json(response.json()) # Display API response
            else:
                st.error(f"Failed to upload file. Status code: {response.status_code}")
                st.write(response.text)
        
        except requests.exceptions.RequestException as e:
            st.error(f"An error occurred while connecting to the API: {e}")



st.title("Envía una pregunta a la base de conocimiento ")

# 1. Cuadro de texto para múltiples caracteres (área de texto)
# El parámetro height define la altura visual en píxeles
user_input = st.text_area(
    label="Escribe tu pregunta aquí:",
    placeholder="Pregunta...",
    height=300 
)

# 2. Botón para enviar los datos
if st.button("Enviar a la API"):
    if user_input.strip() == "":
        st.warning("Por favor, escribe algo antes de enviar.")
    else:
        # Configuración de la API
        api_url = "http://127.0.0.1:8000/process_text"
        payload = {"texto": user_input}
        
        try:
            with st.spinner("Enviando datos..."):
                # Realizar la petición POST
                response = requests.post(
                    api_url,
                    headers={
                        "accept": "application/json",
                        "Content-Type": "application/json"
                    },
                    json={"question": user_input}
                )
            
                
            if response.status_code == 200:
                st.success("¡Datos enviados con éxito!")
                st.json(response.json()) # Muestra la respuesta de la API
            else:
                st.error(f"Error en la API. Código de estado: {response.status_code}")
                
        except Exception as e:
            st.error(f"Ocurrió un error de conexión: {e}")

