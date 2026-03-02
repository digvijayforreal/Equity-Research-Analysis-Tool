"""
Equity Research Analysis Tool
Using Google Gemini (Free API) - SIMPLIFIED VERSION
"""

import os
import streamlit as st
import pickle
import time
import google.generativeai as genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Page configuration
st.set_page_config(page_title="Equity Research Analysis Tool", page_icon="📈")
st.title("📈 Equity Research Analysis Tool")
st.sidebar.title("News Article URLs")

# Get API key from user
api_key = st.sidebar.text_input("Enter your Google API Key:", type="password", 
                                help="Get free API key from https://aistudio.google.com/app/apikey")

# Initialize session state
if 'processed' not in st.session_state:
    st.session_state.processed = False

# Input URLs
urls = []
for i in range(3):
    url = st.sidebar.text_input(f"URL {i+1}")
    if url:
        urls.append(url)

process_url_clicked = st.sidebar.button("Process URLs")
file_path = "faiss_store_gemini.pkl"

main_placeholder = st.empty()

if process_url_clicked and api_key:
    try:
        # Load data from URLs
        main_placeholder.text("Loading data from URLs... ⏳")
        loader = UnstructuredURLLoader(urls=urls)
        data = loader.load()
        
        # Split data into chunks
        main_placeholder.text("Splitting text into chunks... ✂️")
        text_splitter = RecursiveCharacterTextSplitter(
            separators=['\n\n', '\n', '.', ','],
            chunk_size=1000,
            chunk_overlap=200
        )
        docs = text_splitter.split_documents(data)
        
        # Create embeddings and save to FAISS index
        main_placeholder.text("Building embeddings and knowledge base... 🧠")
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        vectorstore = FAISS.from_documents(docs, embeddings)
        
        # Save the FAISS index to a pickle file
        with open(file_path, "wb") as f:
            pickle.dump(vectorstore, f)
        
        st.session_state.processed = True
        main_placeholder.text("✅ Processing complete! You can now ask questions.")
        time.sleep(2)
        main_placeholder.empty()
        
    except Exception as e:
        st.error(f"Error during processing: {str(e)}")

elif process_url_clicked and not api_key:
    st.warning("⚠️ Please enter your Google API key first!")

# Question answering section
st.header("Ask Questions About Your Articles")

query = st.text_input("Enter your question:")

if query and api_key:
    if os.path.exists(file_path):
        try:
            # Configure Gemini
            genai.configure(api_key=api_key)
            
            # Load the FAISS index
            with open(file_path, "rb") as f:
                vectorstore = pickle.load(f)
            
            # Get relevant documents
            with st.spinner("Analyzing..."):
                retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
                docs = retriever.invoke(query)
                
                # Format context and sources
                sources = []
                context_parts = []
                for doc in docs:
                    context_parts.append(doc.page_content)
                    source = doc.metadata.get('source', 'Unknown')
                    if source not in sources:
                        sources.append(source)
                
                context = "\n\n".join(context_parts)
                
                # Create the prompt
                prompt = f"""You are an equity research analyst. Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context: {context}

Question: {query}

Answer: Provide a detailed answer based on the context above."""
                
                # Get answer from Gemini - using the stable v1 model
                model = genai.GenerativeModel('gemini-2.5-flash')
                response = model.generate_content(prompt)
                answer = response.text
            
            # Display answer
            st.subheader("Answer:")
            st.write(answer)
            
            # Display sources
            if sources:
                st.subheader("Sources:")
                for source in sources:
                    st.write(f"- {source}")
        
        except Exception as e:
            st.error(f"Error: {str(e)}")
            if "API" in str(e) or "key" in str(e).lower():
                st.info("Your API key may be invalid. Get a new one at: https://aistudio.google.com/app/apikey")
    else:
        st.warning("⚠️ Please process URLs first before asking questions!")

elif query and not api_key:
    st.warning("⚠️ Please enter your Google API key first!")

# Instructions
with st.expander("ℹ️ How to use this tool"):
    st.markdown("""
    ### Steps:
    1. **Get a free Google API key** from [Google AI Studio](https://aistudio.google.com/app/apikey)
    2. Enter your API key in the sidebar
    3. Paste up to 3 news article URLs in the sidebar
    4. Click "Process URLs" to analyze the articles
    5. Ask questions about the content!
    
    ### Example URLs to try:
    - Financial news from Reuters, Bloomberg, CNBC
    - Company announcements and press releases
    - Industry analysis articles
    
    ### Example Questions:
    - "What are the key financial highlights?"
    - "Summarize the main points of these articles"
    - "What is the sentiment about the company?"
    - "What are the risks mentioned?"
    """)

# Footer
st.sidebar.markdown("---")
st.sidebar.info("💡 This tool uses Google's free Gemini API for answers + free local embeddings!")
