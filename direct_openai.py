
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client using the API key
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def summarize_text(text: str) -> str:
    """
    Summarize the input text using the OpenAI SDK directly.
    This implementation does not use LangChain.
    """

# - Define the prompt manually
# - You manually construct the prompt.
# - You insert dynamic values using Python f-strings.
# - You manage the prompt as a normal string.
    prompt = f"""
    You are a helpful text summarization assistant.

    Summarize the following text in simple and concise language.
    Keep the summary within 3-4 sentences.

    Text:
    {text}
    """

    # Send the prompt directly to the OpenAI model
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )
# 1. Print complete response object
    print("\n========== COMPLETE OPENAI RESPONSE ==========")
    print(response)

    # 2. Print generated content
    print("\n========== GENERATED CONTENT ==========")
    print(response.choices[0].message.content)

    # 3. Print model information
    print("\n========== MODEL INFORMATION ==========")
    print(response.model)

    # 4. Print token usage
    print("\n========== TOKEN USAGE ==========")
    print(response.usage)

    # 5. Print response ID
    print("\n========== RESPONSE ID ==========")
    print(response.id)

    # 6. Print finish reason
    print("\n========== FINISH REASON ==========")
    print(response.choices[0].finish_reason)

    # 7. Print message details
    print("\n========== MESSAGE DETAILS ==========")
    print(response.choices[0].message)
    # Extract and return the generated summary
    return response.choices[0].message.content
