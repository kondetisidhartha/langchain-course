from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()


llm = ChatOpenAI(temperature=1, model="gpt-6-luna")
tools = [TavilySearch()]
agents = create_agent(tools=tools, model=llm)


def main():
    result = agents.invoke({"messages": HumanMessage(content="Search for 3 jobs of AI Engineer on LinkedIn in Hyderabad, Telangana?")})
    print(result)


if __name__ == "__main__":
    main()
