import json
from typing import Any, Dict
from pathlib import Path
from fastapi import FastAPI

script_dir = Path(__file__).parent

# creating app
app = FastAPI()

#GET Inventory
@app.get("/stores/{store_id}/inventory")
def get_inventory(store_id: str):
    file_path = script_dir / "data" / store_id / "inventory.json"
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

#GET Items
@app.get("/stores/{store_id}/items")
def get_item(store_id: str):
    file_path = script_dir / "data" / store_id / "items.json"
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

#GET Recipe
@app.get("/stores/{store_id}/recipe")
def get_recipe(store_id: str):
    file_path = script_dir / "data" / store_id / "recipe.json"
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data