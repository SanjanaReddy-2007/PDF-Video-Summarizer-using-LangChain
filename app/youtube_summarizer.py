import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import YoutubeLoader
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

os.environ["GOOGLE_API_KEY"] = "AIzaSyDbpkAAVqNUsVT9NmXlxVPk9vRzQUcFCQM"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

print("--- Fetching Transcript ---")
loader = YoutubeLoader.from_youtube_url(
    "https://www.youtube.com/watch?v=T-D1OfcDW1M",
    add_video_info=False,
    language=["en", "en-US"]
)

docs = loader.load()

template = """

Summarize the following Youtube video transcript in  bullet points.

Transcript:
{transcript}
"""

prompt = PromptTemplate.from_template(template)

chain = prompt | llm

print("--- Generating Summary ---")
result = chain.invoke({"transcript" : docs[0].page_content})

print(result.content)