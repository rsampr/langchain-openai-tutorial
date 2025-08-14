from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def build_llm():
    load_dotenv()
    return ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

def main():
    llm = build_llm()
    text_path = Path("docs") / "sample.txt"
    if not text_path.exists():
        raise FileNotFoundError("Put a text file at docs/sample.txt")
    raw_text = text_path.read_text(encoding="utf-8", errors="ignore")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200, chunk_overlap=150,
        separators=["\n\n", "\n", ".", " ", ""]
    )
    chunks = splitter.split_text(raw_text)

    map_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a precise summarizer."),
        ("user", "Summarize this chunk in 2–3 bullet points:\n\n{chunk}")
    ])
    map_chain = map_prompt | llm | StrOutputParser()
    bullets = map_chain.batch([{"chunk": c} for c in chunks], {"max_concurrency": 4})

    reduce_prompt = ChatPromptTemplate.from_messages([
        ("system", "You combine bullet points into a concise executive summary."),
        ("user", "Combine these bullets into a 6–8 sentence summary:\n\n{bullets}")
    ])
    reduce_chain = reduce_prompt | llm | StrOutputParser()
    final = reduce_chain.invoke({"bullets": "\n".join(bullets)})

    print("\n--- Final Summary ---\n" + final)

if __name__ == "__main__":
    main()
