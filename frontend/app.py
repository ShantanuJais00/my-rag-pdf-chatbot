import streamlit as st
import requests

# Set page config
st.set_page_config(page_title="RAG Application", page_icon="🤖", layout="wide")

st.title("📚 RAG Chat Application")
st.markdown("Ask questions based on your uploaded PDF document. Make sure the FastAPI backend is running!")

# Backend API URLs
BACKEND_URL = "http://localhost:8000"
UPLOAD_ENDPOINT = f"{BACKEND_URL}/upload"
QUERY_ENDPOINT = f"{BACKEND_URL}/query"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for file upload
with st.sidebar:
    st.header("Document Upload")
    uploaded_file = st.file_uploader("Upload a PDF document", type="pdf")
    
    if st.button("Process Document"):
        if uploaded_file is not None:
            with st.spinner("Processing document..."):
                try:
                    # Send file to backend
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    response = requests.post(UPLOAD_ENDPOINT, files=files)
                    
                    if response.status_code == 200:
                        st.success("Document processed and saved to ChromaDB successfully!")
                        # Clear chat history when new document is processed
                        st.session_state.messages = []
                    else:
                        st.error(f"Error processing document: {response.json().get('detail', 'Unknown error')}")
                except requests.exceptions.ConnectionError:
                    st.error("Failed to connect to backend. Please ensure the FastAPI server is running on port 8000.")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        else:
            st.warning("Please upload a PDF file first.")

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question about your document..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Send query to backend
                payload = {"question": prompt}
                response = requests.post(QUERY_ENDPOINT, json=payload)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer provided by the model.")
                    st.markdown(answer)
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    error_detail = response.json().get('detail', 'Unknown error')
                    st.error(f"Error querying backend: {error_detail}")
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to backend. Please ensure the FastAPI server is running on port 8000.")
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
