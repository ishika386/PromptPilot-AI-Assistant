from langchain_core.prompts import PromptTemplate

content_prompts = {
    "Story Generator": PromptTemplate(
        input_variables=["user_input"],
        template="""
Write a creative short story based on:

{user_input}
"""
    ),
    "Blog Writer": PromptTemplate(
        input_variables=["user_input"],
        template="""
Write a professional blog post about:

{user_input}
"""
    ),
    "Startup Idea": PromptTemplate(
        input_variables=["user_input"],
        template="""
Generate an innovative startup idea based on:

{user_input}

Include:
- Problem
- Solution
- Target Audience
"""
    )
}