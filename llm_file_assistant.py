import os
import google.generativeai as genai
from dotenv import load_dotenv

from fs_tools import read_file, list_files, write_file, search_in_file

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create model with tools
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    tools=[read_file, list_files, write_file, search_in_file]
)

# Start chat with system behavior
chat = model.start_chat(history=[
    {
        "role": "user",
        "parts": ["You are a smart file assistant that uses tools to read, search, and write files."]
    }
])


def run_agent(query: str):
    try:
        response = chat.send_message(query)

        part = response.candidates[0].content.parts[0]

        if hasattr(part, "function_call"):
            function_name = part.function_call.name
            args = dict(part.function_call.args)

            tool_map = {
                "read_file": read_file,
                "list_files": list_files,
                "write_file": write_file,
                "search_in_file": search_in_file
            }

            result = tool_map[function_name](**args)

            follow_up = chat.send_message({
                "function_response": {
                    "name": function_name,
                    "response": result
                }
            })

            return follow_up.text

        return response.text

    except Exception as e:
        return f"Error: {str(e)}"


# CLI Runner
if __name__ == "__main__":
    print("LLM File Assistant Started (Gemini)\n")
    while True:
        query = input("Enter query: ")
        print("\n", run_agent(query))