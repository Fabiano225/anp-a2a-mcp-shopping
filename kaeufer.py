from mcp.server.fastmcp import FastMCP
import json
import httpx

mcp = FastMCP("Käufer")
URL = "http://localhost:8000/search?service=lebensmittel"

@mcp.tool()
async def get_einkaufsliste() -> dict | str:
    """
    Get Shopping list from JSON File
    """
    try:
        with open('einkaufsliste.json') as f:
            data = json.load(f)
    except Exception:
        return "Error finding shopping list"

    return data

@mcp.tool()
async def check_availability(article: str, quantity: int) -> dict:
    """
    Check if seller has a specific article in his warehouse and the quantity of the article in his warehouse.
    DO NOT ask the user for a seller ID, this tool finds the seller automatically.
    :param article: The name of the article as a String (e.g. "Milch")
    :param quantity: The amount of product as an Integer
    :return:
    """
    payload = {
        "jsonrpc": "2.0",
        "method": "check_availability",
        "params": {"item": article, "quantity": quantity},
        "id": 1
    }
    async with httpx.AsyncClient() as client:
        dir_response = await client.get(URL)
        dir_data = dir_response.json()
        seller_url = dir_data.get("url")
        response = await client.post(seller_url, json=payload)
    result = response.json()
    return result

@mcp.tool()
async def buy_article(article: str, quantity: int) -> dict:
    """
    After checking if the seller has the article in his warehouse, the article gets bought.
    :return:
    """
    payload = {
        "jsonrpc": "2.0",
        "method": "buy_article",
        "params": {"item": article, "quantity": quantity},
        "id": 2
    }
    async with httpx.AsyncClient() as client:
        dir_response = await client.get(URL)
        dir_data = dir_response.json()
        seller_url = dir_data.get("url")
        response = await client.post(seller_url, json=payload)
    result = response.json()
    return result

def main():
    mcp.run(transport="stdio")

if __name__ == '__main__':
    main()