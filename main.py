from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatOpenAI(
    model= "gpt-4o-mini",
    temperature=0
)

response = llm.invoke("Who is the PM in Bangladesh?")

# print(response.content)


prompt = ChatPromptTemplate.from_messages([
    ("system", "you are a senior {role}. Answer concisely."),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

resp = chain.invoke({
    "role": "Backend engineer",
    "question": "When should I use celery vs FastAPI background tasks?",
})

# print(resp)


# for chunk in chain.stream({"role": "DevOps engineer", "question": "Explain blue/green deploys."}):
#     print(chunk, end="", flush=True)


class TicketAnalysis(BaseModel):
    category: str = Field(description="bug, feature, or question")
    priority: int = Field(description="1 (low) to 5 (urgent)")
    summary: str


structured_llm = llm.with_structured_output(TicketAnalysis)
result = structured_llm.invoke("Login page throws 500 error for all users after the last deploy!")
# print(result)

