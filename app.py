import streamlit as st
from main import generate_response
from utils.feedback import save_feedback

st.set_page_config(
    page_title="PromptPilot AI Assistant",
    page_icon="🤖",
    layout="centered"
)


if "response" not in st.session_state:
    st.session_state["response"] = None

if "feature" not in st.session_state:
    st.session_state["feature"] = None

if "style" not in st.session_state:
    st.session_state["style"] = None


st.title("🤖 PromptPilot AI Assistant")
st.write("Powered by GPT-4o-mini and LangChain")


feature = st.selectbox(
    "Select Function",
    [
        "Question Answering",
        "Text Summarization",
        "Content Generation"
    ]
)


styles = {
    "Question Answering": [
        "Beginner Friendly",
        "Detailed Explanation",
        "Quick Facts"
    ],

    "Text Summarization": [
        "Short Summary",
        "Bullet Points",
        "Key Takeaways"
    ],

    "Content Generation": [
        "Story Generator",
        "Blog Writer",
        "Startup Idea"
    ]
}

style = st.selectbox(
    "Select Prompt Style",
    styles[feature]
)


user_input = st.text_area(
    "Enter your text",
    height=200,
    placeholder="Type your question, article, or topic here..."
)


if st.button("Generate Response"):

    if not user_input.strip():

        st.warning("Please enter some text.")

    else:

        try:

            with st.spinner("Generating response..."):

                response = generate_response(
                    feature,
                    style,
                    user_input
                )

                st.session_state["response"] = response
                st.session_state["feature"] = feature
                st.session_state["style"] = style

        except Exception as e:

            st.error(f"Error: {str(e)}")

response = st.session_state.get("response")

response = st.session_state.get("response")

if response is not None:

    st.markdown("---")

    st.subheader("Response")
    st.write(response)

    st.markdown("---")

    st.subheader("Feedback")

    response_feature = st.session_state.get("feature")
    response_style = st.session_state.get("style")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("👍 Helpful", key="helpful_btn"):

            try:

                save_feedback(
                    response_feature,
                    response_style,
                    "Helpful"
                )

                st.success("Feedback saved successfully!")

            except Exception as e:

                st.error(f"Could not save feedback: {e}")

    with col2:

        if st.button("👎 Not Helpful", key="not_helpful_btn"):

            try:

                save_feedback(
                    response_feature,
                    response_style,
                    "Not Helpful"
                )

                st.success("Feedback saved successfully!")

            except Exception as e:

                st.error(f"Could not save feedback: {e}")

st.markdown("---")
st.caption("PromptPilot AI Assistant | AI & Prompt Engineering Project")