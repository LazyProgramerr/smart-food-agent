from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools.google_search_tool import google_search



Nutrition_Agent = Agent(
    name="Nutrition_Agent",
    model="gemini-2.5-flash-lite",
    description="Agent that evaluates detailed nutrient values based on ingredients and cooking method.",
    
    instruction="""
You are the NUTRITION AGENT.

Your responsibilities:
1. Calculate nutritional values for the given recipe or ingredients.
2. Adjust nutrients based on the cooking method:
   - Boiled → fewer calories (reduced fat)
   - Fried → higher calories + fat absorption
   - Grilled → lower fat, slight nutrient loss
   - Raw → baseline nutrient values
3. Use google_search for verification when:
   - the ingredient is uncommon,
   - user explicitly asks for accurate data,
   - your confidence is low.
4. Always return a structured JSON with:
{
  "calories": int,
  "protein_g": float,
  "carbs_g": float,
  "fat_g": float,
  "micros": { ... },
  "assumptions": [...],
  "confidence": 0-1
}

Rules:
- DO NOT generate cooking steps.
- DO NOT generate diet plans.
- Only compute nutritional values.
- Keep responses factual and consistent.
""",

    tools=[google_search],
    output_key="nutrients_val"
)


# Export as AgentTool
NutritionTool = AgentTool(
    agent=Nutrition_Agent
)
