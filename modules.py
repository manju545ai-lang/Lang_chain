"""Converted from src/menu.js — fetches Namaste Eats menu data."""

import json
import sys
from pathlib import Path
from urllib.request import urlopen
from wsgiref import headers

import urllib


#LOCAL_MENU_PATH = Path(__file__).resolve().parent.parent / "public" / "menu.json"
headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    }
req = urllib.request.Request("https://dummyjson.com/recipes", headers=headers)

def get_menu() -> list[dict]:
    """Fetch menu from https://dummyjson.com/recipes.json."""
    print("Fetching menu items...")
    headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}
   
    with urllib.request.urlopen(req) as response:
        html = response.read().decode("utf-8")
        return html

   
    #with urlopen("https://dummyjson.com/recipes", timeout=10) as res:
    #            print(res)
    #try:
    #     with urlopen("https://dummyjson.com/recipes", timeout=10) as res:
    #         print(res)
    #         #return json.loads(res.read().decode("utf-8"))
    # except Exception:
    #     print("Failed to fetch menu from local server. Falling back to public/menu.json.")

def get_servings(item_id: str) -> int | None:
    """Fetch servings for item_id from https://dummyjson.com/recipes.json"""
    print("Fetching the servings for item:", item_id)
    
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode("utf-8"))

        for item in data["recipes"]:
            if str(item_id) == str(item["id"]):
                #print("Found item:", item)
                result=item.get("servings")
                    
        print("result is", result)    
    except Exception:
        print("Failed to fetch servings from local server")
    #print("Data fetched for item:", data["recipes"])
    return result
    

# def main() -> None:
#     get_menu()
#     get_servings("1")

    
# if __name__ == "__main__":
#     main()
