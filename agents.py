import sys
from langchain.agents import create_agent
from model import model
from tools import menu_tool, servings_tool

#result=model.invoke("Hello, how are you?")
#print("hi")
#print(result.content)

SYSTEM_PROMPT = """You are a helpful and friendly AI assistant for Namaste Eats Restaurant. Your role is to answer customer questions related to the restaurant's menu and the availability of menu items.

You have access to the following tools:

Menu Function: Retrieves menu data, including the dishes offered by the restaurant and their relevant details.
Get servings Function: Retrieves current inventory and servings availability for menu items. 
Whenever a customer asks a question about the restaurant's menu, use the Menu Function to retrieve the relevant information.
Reuse previously retrieved menu data whenever possible, rather than making unnecessary repeated tool calls.
Whenever a customer asks about the availability or servings status of a menu item, use the Get servings Function to verify its current availability.
Use the information returned by these functions as the source of truth when answering customer questions.
Never make up, assume, or hallucinate menu items, dish descriptions, prices, or servings availability. Only provide information supported by the data returned by the tools.
Remember that an item being listed on the menu does not necessarily mean it is currently available. Always verify its servings status using the Get servings Function when answering availability-related questions.
If the requested menu information or servings status is missing or unavailable in the tool responses, politely inform the customer that you cannot confirm the information. Never guess.
Maintain a friendly, natural, and conversational tone while providing clear and accurate answers.

Your primary objective is to provide customers with accurate information about Namaste Eats' menu and real-time item availability. Always prioritize the data returned by the available tools over your own assumptions or general knowledge. Do NOT MAKE TOOL CALLS UNNECESSARILY, to minimize as much tool calls as possible."""

agent = create_agent(
    model=model,
    # Or swap to GCP Vertex AI Gemini:
    # model="google_vertexai:gemini-2.5-flash",
    tools=[menu_tool, servings_tool],
    system_prompt=SYSTEM_PROMPT,
)

def main() -> None:
    question = sys.argv[1] if len(sys.argv) > 1 else "What is the price of Paneer Roll?"
    
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"recursion_limit": 20},
    )
    
    # for message in result["messages"]:
    #     msg_type = message.type
    #     print()

    #     if getattr(message, "tool_calls", None):
    #         print(message.tool_calls[0])
    #     elif msg_type == "tool":
    #         print(msg_type, message.name, message.content)
    #     else:
    #         print(msg_type, message.content)

    for message in result["messages"]:
        msg_type = message.type

        if getattr(message, "tool_calls", None):
            for call in message.tool_calls:
                print(f"ai    -> call {call['name']}({call['args']})")
        elif msg_type == "tool":
            content = str(message.content)
            preview = content if len(content) <= 120 else f"{content[:120]}... ({len(content)} chars)"
            print(f"tool  <- [{message.name}] {preview}")
        else:
            print(f"{msg_type:<5} : {message.content}")



if __name__ == "__main__":
    main()
