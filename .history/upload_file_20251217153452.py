import streamlit as st
import requests
import os

# Define the API endpoint URL
# If the API is running locally on port 5000
API_URL = "127.0.0.1" 

st.title("File Uploader to API")

uploaded_file = st.file_uploader("Choose a file...", type=["pdf", "png", "jpg", "txt"])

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

