import os
from dotenv import load_dotenv
load_dotenv()
USE_REAL_API = os.getenv("USE_REAL_API", "false").lower() == "true"



def generate_test_cases():
    if not USE_REAL_API:
        #mock mode (default)
        return[f"Mock Test Case {i}" for i in range(1,21)]
    
    #Real mode (when API key is available)
    from langchain_openai import ChatOpenAI
    from langchain.prompts import PromptTemplate
    llm = ChatOpenAI(
        model="gpt-4.1", 
        temperature=0.7,
    )

    #prompt for test casaes
    template = """
    You are a test planner for math puzzle game.
    Generate 20 unique  candidate test cases as short steps.
    Each case should descirbe input + expected outcome.
    Return them as a numbered list.
    """
    prompt = PromptTemplate(template=template, input_variables=[])

    result = llm.invoke(prompt.format())
    if isinstance(result.content, str):
        content_str = "\n".join(str(item) for item in result.content)
    else:
        content_str = str(result.content)

    cases = content_str.strip().split("\n")
    
    return [case.strip() for case in cases if case.strip()]

