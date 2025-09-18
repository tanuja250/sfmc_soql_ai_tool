#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# sfmc_soql_generator.py

from data_extensions import SFMC_SCHEMA, SFMC_CONTEXT, get_de_schema_string
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=GOOGLE_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# Build the prompt for Gemini
def build_prompt(user_task: str) -> str:
    schema_info = ""
    for de_name in SFMC_SCHEMA:
        schema_info += get_de_schema_string(de_name) + "\n"

    full_prompt = f"""
You are an expert Salesforce Marketing Cloud (SFMC) SOQL query writer.

Here are the available Data Extensions and their schemas:

{schema_info}

General SFMC SOQL context:
{SFMC_CONTEXT}

User Request:
{user_task}

IMPORTANT INSTRUCTIONS:
- ONLY return the SOQL query.
- Do NOT include explanations, notes, or extra text.
- Do NOT add ```sql or any formatting.
- Ensure the query is valid SFMC SOQL.
"""
    return full_prompt

# Generate SOQL query
def generate_SOQL_query(user_task: str) -> str:
    try:
        prompt_template = build_prompt(user_task)
        response = model.generate_content(prompt_template)

        SOQL_query = response.text.strip()

        # Basic post-processing to strip code fences
        if SOQL_query.lower().startswith("```sql"):
            SOQL_query = SOQL_query[len("```sql"):].strip()
        elif SOQL_query.lower().startswith("```soql"):
            SOQL_query = SOQL_query[len("```soql"):].strip()

        if SOQL_query.endswith("```"):
            SOQL_query = SOQL_query[:-3].strip()

        return SOQL_query

    except Exception as e:
        return f"Error generating SOQL: {e}"

# Interactive CLI
if __name__ == "__main__":
    print("--- SFMC Natural Language to SOQL Generator ---")
    print("Enter 'exit' to quit.")

    while True:
        user_prompt = input("\nEnter your request: ")
        if user_prompt.lower() == "exit":
            break

        print("\nGenerating SOQL...")
        generated_SOQL = generate_SOQL_query(user_prompt)

        print("\nGenerated SFMC SOQL Query:\n")
        print(generated_SOQL)
        print("\n--- Copy and paste this into SFMC Query Activity ---")


# In[ ]:





# In[ ]:




