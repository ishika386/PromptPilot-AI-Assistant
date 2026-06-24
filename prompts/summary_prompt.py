from langchain_core.prompts import PromptTemplate

summary_prompts = {
    "Short Summary": PromptTemplate(
        input_variables=["user_input"],
        template="""
Summarize the following text in 4-5 sentences.

Text:
{user_input}
"""
    ),

    "Bullet Points": PromptTemplate(
        input_variables=["user_input"],
        template="""
Summarize the following text into bullet points.

Text:
{user_input}
"""
    ),

    "Key Takeaways": PromptTemplate(
        input_variables=["user_input"],
        template="""
Extract the key takeaways from the following text.

Text:
{user_input}
"""
    )
}