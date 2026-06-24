from langchain_core.prompts import PromptTemplate

qa_prompts = {
    "Beginner Friendly": PromptTemplate(
        input_variables=["user_input"],
        template="""
You are a friendly teacher.

Explain the following topic in simple language that a beginner can understand.

Question:
{user_input}
"""
    ),
    "Detailed Explanation": PromptTemplate(
        input_variables=["user_input"],
        template="""
You are an expert educator.

Provide a detailed explanation with examples.

Question:
{user_input}
"""
    ),

    "Quick Facts": PromptTemplate(
        input_variables=["user_input"],
        template="""
Provide a concise factual answer.

Question:
{user_input}
"""
    )
}