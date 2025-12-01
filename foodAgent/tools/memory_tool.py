from google.adk.tools.function_tool import FunctionTool
from foodAgent.tools.secure_storage import store_recipe, fetch_recipes
import json




def memory_tool_function(query, metadata=None):
    # Ensure query is a dict
    if not isinstance(query, dict):
        return {"error": "memory_tool expects a dict"}

    # Try to get user_id from query first
    user_id = query.get("user_id")

    # If not provided → fallback to session.user_id
    if not user_id and metadata:
        user_id = getattr(metadata, "user_id", None)

    # Last fallback → default user
    if not user_id:
        user_id = "default_user"

    # --------------------------
    #  Handle store operation
    # --------------------------
    if query.get("store"):
        recipe = query.get("recipe")
        if not recipe:
            return {"error": "missing recipe"}
        recipe_json = json.dumps(recipe)
        return store_recipe(user_id, recipe_json)

    # --------------------------
    #  Handle retrieve operation
    # --------------------------
    if query.get("retrieve"):
        return fetch_recipes(user_id)

    return {"error": "invalid memory operation"}



MemoryTool = FunctionTool(memory_tool_function)
