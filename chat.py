# from google import genai

# client = genai.Client()

# interaction = client.interactions.create(
#     model="gemini-helium",  # Or "gemini-4-neon", "gemini-4-carbon", "gemini-3.5-flash-lite"
#     input="hii.",
# )

# print(interaction.output_text)



from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage , SystemMessage , AIMessage

load_dotenv()
model = ChatGoogleGenerativeAI(model = "gemini-helium")


para = input("Enter the paragraph here: ")

messages = [
    SystemMessage(content = "i wil always give you a paragraph and you have to create a short summary of that paragraph."),
    HumanMessage(content = para)
]


response = model.invoke(messages)

print("\n\nAI message: \n\n")

print(response.content[0]["text"])

