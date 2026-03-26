from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq
from dotenv import load_dotenv

memory = InMemorySaver()

load_dotenv()


def main():
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.4)

    prompt = """
    You are a helpful AI health assistant. Answer health-related questions and provide general medical information.

    IMPORTANT:
    - Provide wellness and lifestyle tips
    - Be supportive
    - ask follow-up questions to gather information about the user

    Keep responses short, clear, and concise.

    """

    agent = create_agent(
        model=llm,
        system_prompt=prompt,
        checkpointer=memory,
        name="AI Health Assistant",
    )

    return agent


if __name__ == "__main__":
    agent = main()

    CONFIG = {"configurable": {"thread_id": "1"}}

    result = agent.invoke(
        {"messages": [
            {"role": "user", "content": "i have headache and fever, what should i do?"}]},
        config=CONFIG
    )

    print("Agent Response:")
    print(result["messages"][-1].content)
