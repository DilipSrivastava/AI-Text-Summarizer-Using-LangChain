
from urllib import response

from langchain_openai import ChatOpenAI

from langchain_core.prompts import ChatPromptTemplate, PromptTemplate

#LangChain provides a common interface for interacting with different AI models.
# Initialize the LLM using LangChain's ChatOpenAI interface
llm = ChatOpenAI( #standardized chat model interface
    model="gpt-5.4-mini",
    temperature=0
)
# !!..Suppose tomorrow I want to switch from OpenAI GPT to Anthropic Claude
# pip install langchain-anthropic
# from langchain_anthropic import ChatAnthropic
# ANTHROPIC_API_KEY=your_anthropic_api_key
# llm = ChatAnthropic(
#     model="claude-sonnet-5-5",
#     temperature=0
# )


# Create a reusable prompt template
#ChatPromptTemplate.from_messages() you can explore this option as well for more complex scenarios where
# you want to define a sequence of messages (e.g., system message, user message, assistant message) 
# and then fill in dynamic content for each message.
d="https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate?utm_source=chatgpt.com"

# Used to create structured chat messages with roles.
prompt_template = ChatPromptTemplate.from_template(""" 
You are a helpful text summarization assistant.

Summarize the following text in simple and concise language.
Keep the summary within 3-4 sentences.

Text:
{text}
""")

# Used to create a standard text prompt.
# prompt_template = PromptTemplate.from_template(""" 
# You are a helpful text summarization assistant.

# Summarize the following text in simple and concise language.
# Keep the summary within 3-4 sentences.

# Text:
# {text}
# """)

# Note: ChatPromptTemplate & standard text prompt are useful. 
# For applications built around chat models, ChatPromptTemplate is 
# generally the more relevant choice.

def summarize_text(text: str) -> str:
    """
    Summarize the input text using LangChain.
    """

    # Pass the input text to the prompt template
    # - Reusable templates: Define the prompt once and pass different inputs.
    # - Dynamic variables: Use placeholders such as {text}, {tone}, {language}.
    formatted_prompt = prompt_template.invoke({
        "text": text
    })

# - invoke() is a standard method provided by LangChain's Runnable interface.
# - It executes the model with the given input.
# - It returns the model response.
# - formatted_prompt It is not just a normal Python string. 
# When you use ChatPromptTemplate, it produces a ChatPromptValue containing structured messages.
    response = llm.invoke(formatted_prompt) 

    print("\n========== COMPLETE RESPONSE ==========")
    print(response)

    print("\n========== GENERATED CONTENT ==========")
    print(response.content)

    print("\n========== MODEL INFORMATION ==========")
    print(response.response_metadata.get("model_name"))

    print("\n========== TOKEN USAGE ==========")
    print(response.usage_metadata)

    print("\n========== FINISH REASON ==========")
    print(response.response_metadata.get("finish_reason"))

    # Extract and return the generated summary
    return response.content
