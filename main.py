from dotenv import load_dotenv
from importlib.metadata import version

load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic


def main():
    core_version = version("langchain-core")
    lg_version = version("langgraph")

    print(f"langchain-core version: {core_version}")
    print(f"langgraph version: {lg_version}")

    print("STEP 1 DONE")
    print("Testing OpenAI...")

    try:
        llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
        response = llm.invoke("Say 'setup complete!' in one word")
        print(response.content)
    except Exception as e:
        print("OpenAI failed:", e)

    print("Testing Anthropic...")

    try:
        llm_anthropic = ChatAnthropic(
            model="claude-sonnet-4-5-20250929",
            temperature=0
        )
        response_anthropic = llm_anthropic.invoke(
            "Say 'setup complete!' in one word"
        )
        print(response_anthropic.content)
    except Exception as e:
        print("Anthropic failed:", e)

    print("Setup complete!")



 
    
if __name__ == "__main__":
    main()