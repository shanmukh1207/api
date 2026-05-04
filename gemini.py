from google import genai

question = input("enter your question")

client = genai.Client(api_key="AIzaSyCqIMnS0eyZGqDSVMLqQjd7QW6-LG8u4BU")

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents= question
)
print(response.text)