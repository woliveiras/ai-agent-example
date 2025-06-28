import json
import ollama
from duckduckgo_search import DDGS

# --- 1. Tools / Capabilities ---
#
# This function is a 'tool' that the agent can use to perform web searches.
# It uses the DuckDuckGo search engine to find relevant information based on a query.
def search_web(query: str) -> str:
    """
    Performs a web search using DuckDuckGo. This is a 'tool'.
    """
    print(f"--- ACTION: Executing tool 'search_web' with query: {query} ---")
    ddgs = DDGS()
    results = ddgs.text(keywords=query, max_results=5)
    return json.dumps(results) if results else "[]"

# --- 2. The Main Agent Execution Loop ---
#
# This function runs the agent, which is designed to achieve a specific goal.
# It uses a local LLM (Large Language Model) to reason about the goal and decide
# whether to use tools, like web search, to gather more information.
# In this case the agent's goal is provided as a string argument.
# The agent will print its reasoning and the final answer to the console.
# The agent's reasoning process is divided into several steps:
# 1. Define the goal.
# 2. Initialize the agent with the goal.
# 3. Reason about the goal and decide on the next action.
# 4. If a tool is needed, execute it and gather the results.
# 5. Use the results to generate a final answer.
def run_agent(goal: str):
    """
    This function encapsulates the agent's execution loop.
    """
    print(f"--- GOAL: {goal} ---")
    
    messages = [
        {"role": "user", "content": goal}
    ]

    tools = [
        {
            "type": "function",
            "function": {
                "name": "search_web",
                "description": "Searches the web for information about a topic.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The search query."
                        }
                    },
                    "required": ["query"]
                }
            }
        }
    ]

    # --- 3. Reasoning Engine (The 'Plan' Step) ---
    #
    # This is where the agent uses a local LLM to reason about the goal.
    # It will generate a plan or decide on the next action based on the goal.
    print("--- PLAN: Asking local LLM for the next step... ---")
    response = ollama.chat(
        model="qwen3:0.6b", 
        messages=messages,
        tools=tools
    )

    response_message = response['message']
    messages.append(response_message)

    summary = ""

    # --- 4. The 'Act' and 'Perceive' Steps ---
    # 
    # Here the agent decides whether to use a tool based on the response from the LLM.
    # If the model decides to use a tool, we execute it.
    # If the model does not use a tool, we proceed to generate a final answer.
    if response_message.get('tool_calls'):
        available_tools = {"search_web": search_web}
        
        for tool_call in response_message['tool_calls']:
            function_to_call = available_tools[tool_call['function']['name']]
            function_args = tool_call['function']['arguments']
            
            function_response = function_to_call(query=function_args.get("query"))
            
            print("--- PERCEPTION: Received tool output. ---")
            messages.append(
                {
                    "role": "tool",
                    "content": function_response,
                }
            )

        # --- 5. Final Reasoning ---
        # After executing the tool, we ask the model to generate a final response
        print("--- PLAN: Generating final response based on tool output... ---")
        
        final_response = ollama.chat(
            model="qwen3:0.6b",
            messages=messages,
        )
        summary = final_response['message']['content']
    else:
        print("--- INFO: Model provided a direct answer without using tools. ---")
        summary = response_message.get('content', "The model did not provide a valid response.")

    print(f"\n--- AGENT: Final Answer ---")
    print(summary)

# --- Let's run it ---
if __name__ == "__main__":
    user_goal = "How much are companies like Google, Microsoft, and Amazon investing in AI in 2025?"
    run_agent(user_goal)