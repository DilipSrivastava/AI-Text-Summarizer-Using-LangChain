
import streamlit as st

from direct_openai import summarize_text as direct_summarize
from langchain_version import summarize_text as langchain_summarize


# Configure Streamlit page
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.title("AI Text Summarizer")
st.caption("Compare OpenAI SDK and LangChain implementations")


# Let the user select the implementation
implementation = st.radio(
    "Choose Implementation",
    [
        "Without LangChain (Direct OpenAI SDK)",
        "With LangChain"
    ]
)


# Accept text input from the user
input_text = st.text_area(
    "Enter text to summarize",
    height=250,
    placeholder="Paste your paragraph here..."
)


# Generate summary when the button is clicked
if st.button("Generate Summary", type="primary"):

    if not input_text.strip():
        st.warning("Please enter some text to summarize.")

    else:
        try:
            with st.spinner("Generating summary..."):

                # Execute the selected implementation
                if implementation == "Without LangChain (Direct OpenAI SDK)":
                    summary = direct_summarize(input_text)

                else:
                    summary = langchain_summarize(input_text)

            # Display the generated summary
            st.subheader("Generated Summary")
            st.success(summary)

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")
