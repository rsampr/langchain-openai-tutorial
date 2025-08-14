from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def build_llm():
    load_dotenv()
    return ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

def main():
    llm = build_llm()
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a concise, helpful assistant."),
        ("user", "{question}")
    ])
    chain = prompt | llm | StrOutputParser()
    ans = chain.invoke({"question": "In 2 lines, what is LangChain and when should I use it?"})
    print("\n--- Answer ---\n" + ans)

if __name__ == "__main__":
    main()
