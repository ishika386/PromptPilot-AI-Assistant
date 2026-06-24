import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from prompts.qa_prompt import qa_prompts
from prompts.summary_prompt import summary_prompts
from prompts.content_prompt import content_prompts

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

def get_prompt(feature, style):

    mapping = {
        "Question Answering": qa_prompts,
        "Text Summarization": summary_prompts,
        "Content Generation": content_prompts
    }
    return mapping[feature][style]

def generate_response(feature,style, user_input):

    prompt = get_prompt(feature, style)

    formatted_prompt = prompt.format(
        user_input=user_input
    )

    response = llm.invoke(formatted_prompt)

    return response.content