# 1. LLM 로드
from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline

hf_pipeline = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    device=-1,
    model_kwargs={"dtype": "auto"},
    max_new_tokens=256,
    return_full_text=False,   # 답변만 보고 싶다면 입력프롬프트 출력 제외 설정
)

llm = HuggingFacePipeline(pipeline=hf_pipeline)

# 2. PromptTemplate 정의 (사고 규칙 설계)
from langchain_core.prompts import PromptTemplate

template = """너는 지식이 풍부하고 친절한 AI 도우미야.
아래 질문에 대해 아주 명확하고 핵심적인 내용만 한국어로 답변해줘.

질문: {question}
답변:"""

prompt = PromptTemplate(
    input_variables=["question"],
    template=template
)

# 3. Chain 구성
qa_chain = prompt | llm

# 4. 에이전트 실행
user_question = "LangChain을 사용하면 어떤 점이 좋아?"
response = qa_chain.invoke({"question": user_question})

print(f"\n[질문]: {user_question}")
print(f"[답변]: {response}")
