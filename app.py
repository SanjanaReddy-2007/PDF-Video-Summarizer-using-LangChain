import streamlit as st
from dotenv import load_dotenv
import os
import re

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader, YoutubeLoader
from langchain_core.prompts import PromptTemplate

load_dotenv()

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

st.set_page_config(page_title="AI Summarizer", layout="centered")

st.title("📄🎥 AI Multi-Source Summarizer")

option = st.selectbox("Choose Input Type", ["PDF", "YouTube"])

# -------- PDF SECTION --------
if option == "PDF":
    uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

    if uploaded_file:
        with open("temp.pdf", "wb") as f:
            f.write(uploaded_file.read())

        loader = PyPDFLoader("temp.pdf")
        docs = loader.load()

        pdf_text = "\n".join([page.page_content for page in docs])

        template = """
        Summarize the following PDF content in bullet points:

        {pdf}
        """

        prompt = PromptTemplate.from_template(template)
        chain = prompt | llm

        if st.button("Generate PDF Summary"):
            with st.spinner("Processing..."):
                result = chain.invoke({"pdf": pdf_text})
                st.success("Summary Generated!")
                st.write(result.content)

                os.remove("temp.pdf")

# -------- YOUTUBE SECTION --------
elif option == "YouTube":
    url = st.text_input("Enter YouTube URL")

    # 🔍 Function to validate YouTube URL
    def is_valid_youtube(url):
        pattern = r"(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+"
        return re.match(pattern, url)

    if st.button("Generate YouTube Summary"):
        if not url:
            st.error("Please enter a URL")
        elif not is_valid_youtube(url):
            st.error("Invalid YouTube URL ❌")
        else:
            with st.spinner("Fetching transcript..."):
                try:
                    loader = YoutubeLoader.from_youtube_url(
                        url,
                        add_video_info=False,
                        language=["en", "en-US"]
                    )
                    docs = loader.load()

                    template = """
                    Summarize the following transcript in bullet points:

                    {transcript}
                    """

                    prompt = PromptTemplate.from_template(template)
                    chain = prompt | llm

                    result = chain.invoke({"transcript": docs[0].page_content})

                    st.success("Summary Generated!")
                    st.write(result.content)

                except Exception as e:
                    st.error(f"Error: {str(e)}")