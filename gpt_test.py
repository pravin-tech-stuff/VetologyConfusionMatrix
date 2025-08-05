# pip install openai
import openai
openai.api_key = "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"
#openai.api_key = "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"
def call_gpt():
    print("Sending request to gpt")


    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": "Tell me a fact of X-ray inventor."  
            }
        ]
    )

    print("Response from GPT")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    call_gpt()
