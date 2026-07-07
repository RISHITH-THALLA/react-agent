from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import Tool
from langchain_experimental.utilities import PythonREPL
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langchain_community.tools import DuckDuckGoSearchRun
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite"
)

python_repl = PythonREPL()

python_tool = Tool(
    name="Python",
    func=python_repl.run,
    description="Python code execution"
)

wiki_api = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=5000
)

wiki = WikipediaQueryRun(api_wrapper=wiki_api)

wiki_tool = Tool(
    name="Wikipedia",
    func=wiki.invoke,
    description="Wikipedia Search"
)

search = DuckDuckGoSearchRun()

search_tool = Tool(
    name="DuckDuckGo",
    func=search.invoke,
    description="Internet Search"
)

tools = [
    python_tool,
    wiki_tool,
    search_tool
]

agent = create_react_agent(
    model=llm,
    tools=tools
)