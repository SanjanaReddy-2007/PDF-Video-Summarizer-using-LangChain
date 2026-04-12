from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

def summarize_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    pdf_text = "\n".join([page.page_content for page in docs])

    template = """
    Summarize the following PDF content in bullet points.

    Content:
    {pdf}
    """

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm

    result = chain.invoke({"pdf": pdf_text})
    return result.content


if __name__ == "__main__":
    print(summarize_pdf("sample.pdf"))