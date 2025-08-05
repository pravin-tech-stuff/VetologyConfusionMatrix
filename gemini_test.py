#pip install google-generativeai
import google.generativeai as genai
genai.configure(api_key="AIzaSyD7Azy5oMhzMZIG-eJAm53bbHk7awCygRc")
model = genai.GenerativeModel("gemini-1.5-pro-latest")
response = model.generate_content("Tell me a fact of X-ray inventor.")
print(response.text)