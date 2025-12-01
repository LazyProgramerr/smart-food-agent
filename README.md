# Smart Food Assistant 🧠🍽️

Smart Food Assistant is a Google ADK–based multi‑agent system that helps users plan, understand, and adapt meals. It combines specialized agents for cooking, nutrition, diet planning, validation, and secure memory into a coordinated assistant. The project targets real everyday struggles with food decisions while remaining suitable for academic evaluation and portfolio showcase.

---

## Problem Statement: Everyday Food Pain Points 😓

Many people struggle to make consistent, healthy, and enjoyable food choices. Smart Food Assistant focuses on several common pain points:

- Difficulty choosing recipes that fit time, skill, and available ingredients  
- Not knowing nutritional values or how meals affect health goals  
- Lack of personalized diet suggestions for preferences and restrictions  
- Forgetting past recipes that worked well or were enjoyed  
- Difficulty modifying recipes for calories, macros, allergies, or missing ingredients  

These problems create friction around cooking, meal planning, and following dietary goals.

---

## Solution Overview: A Coordinated Multi‑Agent System 🤝

Smart Food Assistant uses a multi‑agent architecture built on Google ADK. Each agent has a focused responsibility and collaborates through a Root Agent. The system uses structured JSON/dict messages for internal communication, enabling clear responsibilities and traceable reasoning.

The agents can run in parallel and only rerun when needed. A Validator Agent checks outputs and restarts specific agents if something is incorrect or incomplete. A secure Memory Agent keeps user‑specific history, allowing the assistant to become more personalized with every session.

---

## Multi‑Agent Architecture

Smart Food Assistant organizes responsibilities into dedicated agents that work together. The Root Agent coordinates planning, tool selection, and execution for each user request. This structure improves reliability, reusability, and clarity of the system.

### High‑Level Architecture Diagram

The following diagram shows the main components and interactions.

```mermaid
flowchart TD
    U[User Prompt] --> R[Root Agent]
    R --> C[Cooking Agent]
    R --> N[Nutrition Agent]
    R --> D[Diet Agent]
    R --> V[Validator Agent]
    R --> M[Memory Agent]

    C --> V
    N --> V
    D --> V

    R --> T[Tools and APIs]
    T --> N
    T --> C

    M --> R
    R --> UO[Final Answer]
```

---

## Internal Communication and Execution Model

This project follows a structured and robust execution model. It uses patterns that match Google ADK best practices for multi‑agent systems.

- Agents communicate using JSON‑like Python dict objects internally  
- Messages include intent, intermediate results, and validation metadata  
- The Root Agent coordinates when and how to invoke each agent  
- Agents can run in parallel when tasks are independent  
- The system supports selective re‑execution of only affected agents  

The Validator Agent supervises correctness and consistency across agents. If it detects problems, it requests reruns of specific agents without restarting the entire pipeline.

---

## Cooking Agent 👩‍🍳

The Cooking Agent focuses on practical recipe generation and adaptation. It translates user goals and constraints into clear, executable cooking instructions.

Responsibilities include:

- Suggesting recipes from a user’s ingredients, skill level, and time  
- Explaining step‑by‑step instructions in an accessible way  
- Adapting recipes for portion sizes, equipment, or missing ingredients  
- Collaborating with the Nutrition and Diet Agents to stay consistent  

The Cooking Agent receives structured inputs from the Root Agent and returns structured outputs, which downstream agents and the validator can inspect.

---

## Nutrition Agent 🥦

The Nutrition Agent provides nutritional analysis and health‑oriented reasoning. It focuses on macros, calories, and key nutrients relevant to user goals.

Responsibilities include:

- Estimating nutritional values for recipes and full meal plans  
- Explaining calories, macros, and important micronutrients in simple terms  
- Comparing alternatives when the user wants “healthier” or “lighter” options  
- Using external tools (such as google_search_tool) when needed for factual checks  

It returns structured nutrition summaries that the Validator Agent can verify and the Diet Agent can incorporate into long‑term planning.

---

## Diet Agent 📅

The Diet Agent manages personalization at the diet and planning level. It looks beyond a single meal and considers days or weeks of eating.

Responsibilities include:

- Designing daily or weekly meal plans for specific goals and constraints  
- Respecting allergies, intolerances, cultural preferences, and lifestyle patterns  
- Balancing variety, nutrition, and practicality across days  
- Integrating historical preferences from the Memory Agent  

The Diet Agent outputs structured plans that reference recipes and nutritional targets. The Root and Validator Agents ensure these plans remain coherent and user‑aligned.

---

## Validator Agent ✅

The Validator Agent enforces correctness, consistency, and quality across all agent outputs. It is central to the orchestrated validation loop of this project.

Responsibilities include:

- Checking whether each agent respected user constraints and goals  
- Detecting missing information, contradictions, or obvious errors  
- Requesting targeted reruns of only the agents that produced faulty outputs  
- Ensuring the final response is coherent and aligned with the full user context  

This selective re‑execution strategy supports parallelism while avoiding unnecessary recomputation.

---

## Memory Agent 🔐

The Memory Agent manages offline, per‑user, encrypted memory. It focuses on secure storage and retrieval of structured user data.

Key properties:

- Stores user preferences, dietary restrictions, liked and disliked recipes  
- Uses an encrypted SQLite database to persist information between sessions  
- Organizes data by user or session identifiers for isolation  
- Never exposes raw internals directly to the user interface  

This secure memory allows the system to improve personalization over time. The Root and Diet Agents can query past behavior to tune new recommendations.

---

## Root Agent (Coordinator) 🧩

The Root Agent orchestrates the entire multi‑agent workflow. It acts as the entry point for Google ADK and the overall user experience.

Responsibilities include:

- Parsing user prompts and extracting goals, constraints, and context  
- Deciding which agents to invoke and in what order or in parallel  
- Managing JSON/dict‑based messages between agents  
- Consolidating validated outputs into a single, user‑friendly answer  

The Root Agent also coordinates with the Memory Agent to load prior sessions and store new insights.

---

## Real‑World Usefulness and User Benefits 🌍

Smart Food Assistant targets practical, everyday use while remaining academically rigorous. Users gain several concrete benefits.

- Faster meal decisions that respect time, budget, and ingredients  
- Clear visibility into nutritional values and trade‑offs  
- Personalized diet plans tuned to preferences, restrictions, and goals  
- Automatic recall of past recipes and what worked well  
- Easy recipe modifications for calories, macros, allergies, or substitutions  

Over time, encrypted per‑user memory allows the system to “learn” individual tastes. This leads to better and more relevant suggestions with minimal user effort.

---

## Installation ⚙️

This project runs as a Google ADK application. You need Python and the dependencies defined in the repository.

1. **Clone the repository**

   ```bash
   git clone https://github.com/LazyProgramerr/smart-food-agent.git
   cd smart-food-agent
   ```

2. **Install Python dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (if required)**  
   - Configure any ADK, API, or database settings used by the project  
   - Ensure you follow the repository’s configuration guidelines and secrets handling  

---

## Running the Assistant 🚀

You can run the Smart Food Assistant through the Google ADK CLI. The Root Agent serves as the main entry point.

### Basic Run

Use the default session behavior:

```bash
adk run root_agent
```

This starts an interactive session with the multi‑agent system. The Root Agent will coordinate Cooking, Nutrition, Diet, Validator, and Memory Agents as needed.

### Run with a Session ID

You can bind interactions to a specific session or user identifier. This allows the Memory Agent to persist and reuse context.

```bash
adk run root_agent --session-id "alice_dinner_planning"
```

Use stable session identifiers to maintain continuity across different runs. This is especially useful for long‑term diet planning and preference learning.

---

## Example Prompts to Try 💬

Here are some example prompts that showcase different capabilities of the system.

- “I have chicken, rice, and broccoli. Suggest a healthy dinner under 600 calories.”  
- “Create a 7‑day Mediterranean meal plan for weight loss, about 1800 calories per day.”  
- “Modify this lasagna recipe so it is gluten‑free and lower in fat.”  
- “I liked the pasta you suggested last week. Propose a similar recipe but with more protein.”  
- “Plan three days of vegetarian lunches for work that are quick to prepare.”  
- “Explain the nutritional breakdown of this breakfast and suggest a healthier variation.”  

These prompts activate different agents and demonstrate parallel and selective execution.

---

## Technology Summary 🧪

Smart Food Assistant uses a focused but powerful technology stack. It aligns with the expectations of the Google ADK course.

- **Google ADK** for defining agents, tools, and orchestration  
- **Multi‑agent architecture** with Root, Cooking, Nutrition, Diet, Validator, and Memory Agents  
- **LLMs** for reasoning, recipe generation, explanation, and adaptation  
- **Encrypted SQLite memory** for secure per‑user and per‑session storage  
- **Built‑in tools**, including `google_search_tool`, for factual lookups when required  
- **JSON/dict‑based internal messages** for structured communication among agents  

This combination enables a robust, extensible, and inspectable assistant design.

---

## ADK Course Requirements Alignment 🎓

This project is designed to satisfy typical Google ADK course requirements for a capstone or portfolio project.

- **Multi‑agent architecture**  
  - Separate Cooking, Nutrition, Diet, Validator, Memory, and Root Agents  
  - Clear division of concerns and collaborative workflows  

- **Built‑in tools usage**  
  - Integrates standard ADK tools such as `google_search_tool` where appropriate  
  - Uses tools via orchestrated agents rather than direct user exposure  

- **Memory and sessions**  
  - Encrypted SQLite‑backed Memory Agent  
  - Session‑based runs using `--session-id` for continuity and personalization  

- **Parallel and selective agent execution**  
  - Root Agent can run multiple agents in parallel when tasks allow  
  - Only affected agents are rerun after validation fails  

- **Orchestrated validation loop**  
  - Validator Agent checks outputs for correctness and alignment  
  - Root Agent coordinates a validation‑driven refinement loop before final answers  

These properties make the project suitable for academic grading and demonstration.

---

## Usage Guidelines and Best Practices 📎

For best results, follow these guidelines when interacting with the assistant. They help the agents understand your goals and constraints.

- Specify dietary goals, such as weight loss, muscle gain, or maintenance  
- Mention allergies, intolerances, or religious restrictions explicitly  
- Provide available ingredients and cooking time when asking for recipes  
- Use stable `session-id` values if you want long‑term personalization  

The clearer your constraints, the more effectively the multi‑agent system can coordinate.

---

## Contributing 🤝

Contributions and feedback are welcome. This project can grow into a richer assistant with more tools and specialized agents.

- Open issues for bugs, feature requests, or documentation improvements  
- Follow repository guidelines for code style, testing, and pull requests  
- Respect the security model around encrypted memory and user privacy  

Please review the repository’s contribution guidelines before submitting changes.

---

## Academic and Portfolio Use 📂

Smart Food Assistant is structured to be presentable in academic and professional settings. It demonstrates practical use of advanced concepts while staying grounded in real user needs.

- Clear mapping between requirements and implementation structure  
- Strong emphasis on privacy, personalization, and robustness  
- Demonstrates multi‑agent reasoning, validation, and memory in a realistic domain  

You can reference this repository as a capstone project, research artifact, or portfolio piece that highlights applied AI engineering skills.
