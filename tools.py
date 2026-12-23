"""Approach 2 (Autonomous Agent) — LangChain tools for Namaste Eats Restaurant."""

import sys
from pathlib import Path
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from src.modules import get_menu,get_servings

# Ensure akshay_demo/ root is on sys.path so `src` imports cleanly
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

class servingsInput(BaseModel):
    item_id: str = Field(description="The menu item ID (e.g., '1', '2', '3').")


@tool("menuTool")
def menu_tool() -> list[dict]:
    """This is a tool to get information about the full menu of Namaste Eats Restaurant."""
    return get_menu()


@tool("servingsTool", args_schema=servingsInput)
def servings_tool(item_id: str) -> int | None:
    """This is a tool to fetch the servings availability of the item with item_id."""
    return get_servings(item_id)
