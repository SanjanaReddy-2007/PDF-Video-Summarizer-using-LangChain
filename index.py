import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate

os.environ["GOOGLE_API_KEY"] = "AIzaSyDbpkAAVqNUsVT9NmXlxVPk9vRzQUcFCQM"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

print("--- Loading PDF ---") 

loader = PyPDFLoader(r"C:\Users\User\Pictures\3rdSEMESTERWARRIOR\DSA Syllabus.pdf")
docs = loader.load()

pdf_text = ""
for page in docs:
    pdf_text += page.page_content+"\n"

template = """
Summarize the following pdf content in bullet points.

Content:
{pdf}
"""

prompt = PromptTemplate.from_template(template)

chain = prompt | llm

print("--- Generating Summary ---")
result = chain.invoke({"pdf": pdf_text})

print(result.content)
