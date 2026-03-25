from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")


def generate_pet_name(animal_type, pet_color):
    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=groq_api_key)

    prompt = ChatPromptTemplate.from_template(
        """I have a {animal_type} that is {pet_color}. List 5 cool names for it. Provide only the names in a numbered list. Do not include any introductory text, explanations, or closing remarks.
        """
    )

    chain = prompt | llm
    response = chain.invoke({"animal_type": animal_type, "pet_color": pet_color})
    return response.content
