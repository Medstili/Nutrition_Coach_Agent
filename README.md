# 🥗 Nutrition Coach Agent

## 🥗 Problem Statement

Designing weekly meal plans manually is laborious because it requires significant time investment in researching nutrition facts, balancing macronutrients, checking for allergens, and ensuring variety across multiple days. The repetitive nature of structuring meals, tracking calories, and maintaining dietary restrictions can quickly become mentally exhausting and error‑prone. Manual meal planning also struggles to scale when nutritional goals or family needs increase, forcing individuals to choose between quality and convenience or spend additional effort on constant adjustments. Without automation, people risk inconsistent nutrition, overlooked allergens, and plans that fail to align with long‑term health goals.

## 🔄 Solution Statement

Agents can automatically fetch food nutrition data and recipe details, synthesize them into structured weekly plans, and evaluate those plans against dietary restrictions and health objectives. The MealPlannerAgent generates balanced plans, while the FeedBackAgent reviews them for nutritional adequacy and allergen safety. The RefinerAgent iteratively refines or approves the plan, ensuring quality control through a feedback loop. This automation streamlines the entire planning process—removing the burden of manual research, calculation, and adjustment—while still allowing human users to focus their expertise on personal preferences, cultural context, and creative meal choices.

The **Nutrition Coach Agent** is an intelligent multi-agent system built with Google's Agent Development Kit (ADK) that implements this solution through:

1. **Specialized Agent Architecture**: Decomposing the meal planning task into specialized sub-agents, each handling a specific responsibility
2. **Tool-Based Data Access**: Leveraging dedicated tools to query food databases and recipe repositories
3. **Iterative Refinement Loop**: Implementing a feedback-driven refinement process that ensures quality and completeness
4. **Structured Output**: Generating consistent, structured meal plans with precise nutritional information

## ✅ Value Statement

By automating meal planning, the Nutrition Coach Agent transforms a manual chore into a streamlined, data‑driven process. Users gain:

- **Personalized nutrition** aligned with health goals and restrictions.
- **Allergen safety** through automatic detection and filtering.
- **Consistency and scalability** in weekly planning without repetitive effort.
- **Iterative refinement** that guarantees plans meet standards before approval.
- **Time savings and reduced cognitive load**, freeing users to focus on enjoying meals rather than managing them.

This system delivers trustworthy, reproducible, and adaptable meal plans that improve health outcomes while reducing the stress of daily food decisions.

---

## Architecture

### High-Level Architecture

![Nutrition Coach Agent Architecture](images/Agent_Architecture_V3.drawio.png)

*Detailed architecture diagram showing the complete workflow from user query to final answer, including agent interactions, tools, refinement loop, and database management.*

```
┌─────────────────────────────────────────────────────────────┐
│                    Root Agent Pipeline                       │
│              (SequentialAgent)                               │
│                                                              │
│  ┌──────────────────┐         ┌──────────────────────────┐ │
│  │ MealPlannerAgent │  ────>  │ Plan_refiner_loop_agent │ │
│  │                  │         │   (LoopAgent)            │ │
│  │  ┌────────────┐  │         │                          │ │
│  │  │Food_Agent  │  │         │  ┌──────────────┐       │ │
│  │  └────────────┘  │         │  │FeedBack_Agent│       │ │
│  │  ┌────────────┐  │         │  └──────────────┘       │ │
│  │  │Recipe_Agent│  │         │  ┌──────────────┐       │ │
│  │  └────────────┘  │         │  │Refiner_Agent │       │ │
│  └──────────────────┘         │  └──────────────┘       │ │
│                               └──────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

**Note**: The diagram above shows the simplified view. For a complete detailed architecture diagram including all tools, data flows, session management, and logging, see the image above.

### Component Breakdown

#### 1. **Root Agent Pipeline** (`SequentialAgent`)
- **Name**: `MealPlannerSystemAgentPipLine`
- **Type**: Sequential execution pipeline
- **Sub-agents**: 
  - `MealPlannerAgent` (initial plan generation)
  - `Plan_refiner_loop_agent` (iterative refinement)

#### 2. **MealPlannerAgent**
- **Purpose**: Generates the initial weekly meal plan
- **Responsibilities**:
  - Extracts user information (name, allergies, goals) from input
  - Calls `Food_Agent` to retrieve nutritional information for foods
  - Calls `Recipe_Agent` to fetch recipe details
  - Combines data into a structured 7-day meal plan
  - Ensures dietary restrictions and allergies are respected
  - Balances calories, protein, and sugar according to user goals
- **Output Format**: Structured JSON with fields:
  - `day` (1-7)
  - `meal` (Breakfast, Lunch, Dinner, etc.)
  - `recipe_name`
  - `ingredients` (list)
  - `calories`, 
  - `protein_g`, 
  - `sugar_g`
  - `notes` (optional)

#### 3. **Plan_refiner_loop_agent** (`LoopAgent`)
- **Purpose**: Iteratively refines the meal plan through feedback
- **Max Iterations**: 2 (prevents infinite loops)
- **Sub-agents**:
  - `FeedBack_Agent`: Evaluates plan quality
  - `Refiner_Agent`: Improves plan based on feedback

#### 4. **FeedBack_Agent**
- **Purpose**: Critically evaluates meal plans
- **Evaluation Criteria**:
  - **Structure**: Coverage of all meals (breakfast, lunch, dinner)
  - **Balance**: Distribution of proteins, carbs, fats, fiber, vitamins
  - **Variety**: Diversity to avoid repetition
  - **Practicality**: Accessibility, affordability, ease of preparation
  - **Outcome Alignment**: Match with health goals (energy, weight, muscle, etc.)
- **Output**: 
  - `"APPROVED"` if plan is complete and well-planned
  - 2-3 specific, actionable improvement suggestions otherwise

#### 5. **Refiner_Agent**
- **Purpose**: Refines meal plans based on feedback
- **Logic**:
  - If feedback is `"APPROVED"`, calls `exit_loop` tool to terminate refinement
  - Otherwise, rewrites the meal plan incorporating all feedback suggestions

#### 6. **Food_Agent**
- **Purpose**: Provides nutritional information and allergen details for foods
- **Tool**: `food_db_tool_code`
- **Output Format**: JSON with:
  - `food_name`, 
  - `calories`, 
  - `protein_g`, 
  - `sugar_g`, 
  - `fat_g`, 
  - `fiber_g`
  - `allergens` (list), 
  - `notes` (optional)

#### 7. **Recipe_Agent**
- **Purpose**: Provides structured recipe details
- **Tool**: `recipe_tool_code`
- **Output Format**: JSON with:
  - `recipe_name`, 
  - `ingredients` (list)
  - `calories`, 
  - `protein_g`, 
  - `sugar_g`
  - `notes` (optional)

---

## Tools

### 1. **FoodDBTool** (`food_db_tool_code`)
- **Location**: `tools/FoodDBTool.py`
- **Purpose**: Queries the food database for nutritional information
- **Functionality**:
  - Specific food lookup by name
  - Returns nutritional data (calories, protein, sugar, fat, fiber)
  - Includes allergen information
  - Falls back gracefully if food not found
- **Data Source**: `data/data.py` - `FOODS` dictionary with 40+ food items (data mocks)

### 2. **RecipeTool** (`recipe_tool_code`)
- **Location**: `tools/RecipeTool.py`
- **Purpose**: Retrieves recipe information from the recipe database
- **Functionality**:
  - Specific recipe lookup by name
  - Filter by tags (e.g., "vegetarian")
  - Returns recipe details with nutritional values
  - Supports limit-based (Default — return top N recipes)
- **Data Source**: `data/data.py` - `RECIPES` list with multiple recipe options (data mocks)

### 3. **UserInfo Tools**
- **Location**: `tools/UserInfo.py`
- **Functions**:
  - `save_userinfo`: Stores user information in session state
    - Parameters: `allergies`, `user_name`, `goals`
    - Storage: Session state with `user:` prefix
  - `retrieve_userinfo`: Retrieves stored user information
    - Returns: `user_name`, `goals`, `allergies`
- **Purpose**: Maintains user context across agent interactions

### 4. **ExitLoopTool** (`exit_loop`)
- **Location**: `tools/ExitLoopTool.py`
- **Purpose**: Signals the LoopAgent to terminate refinement
- **Usage**: Called by `Refiner_Agent` when feedback is `"APPROVED"`
- **Returns**: Status indicating plan approval and loop exit

---

## AgentTools

AgentTools are specialized tools that agents use to interact with external systems and data sources. In this system:

### **AgentTool Wrappers**
- **Food_Agent** as AgentTool: Wrapped in `AgentTool(agent=Food_Agent)` for use by `MealPlannerAgent`
- **Recipe_Agent** as AgentTool: Wrapped in `AgentTool(agent=Recipe_Agent)` for use by `MealPlannerAgent`

These allow the `MealPlannerAgent` to delegate specialized tasks to sub-agents while maintaining a clean interface.

### **Function Tools**
- Standard Python functions wrapped as tools:
  - `save_userinfo`, `retrieve_userinfo` (UserInfo tools)
  - `food_db_tool_code`, `recipe_tool_code` (Data access tools)
  - `exit_loop` (Control flow tool)

---

## Technical Stack

- **Framework**: Google Agent Development Kit (ADK)
- **LLM Model**: Google Gemini (configurable via `MODEL_NAME` environment variable)
- **Session Management**: `DatabaseSessionService` with SQLite backend
- **Event Compaction**: Configured to reduce memory usage (compaction every 3 invocations, 1 turn overlap)
- **Retry Configuration**: HTTP retry with exponential backoff (5 attempts, base 7, initial delay 1s)
- **Logging**: File-based logging with DEBUG level to `logs/logger.log`

---

## Workflow Example

1. **User Input**: "Hello, I'm Mohamed. Create a weekly meal plan. I'm allergic to peanuts and gluten. The plan should focus on high-protein, low-sugar meals."

2. **MealPlannerAgent Processing**:
   - Extracts: name="Mohamed", allergies=["peanuts", "gluten"], goals=["high-protein", "low-sugar"]
   - Calls `Food_Agent` to get nutritional data for candidate foods
   - Calls `Recipe_Agent` to fetch suitable recipes
   - Filters out recipes containing peanuts or gluten
   - Generates structured 7-day meal plan

3. **Plan_refiner_loop_agent Processing**:
   - **Iteration 1**:
     - `FeedBack_Agent` evaluates the plan
     - If not approved, provides specific feedback
     - `Refiner_Agent` incorporates feedback and regenerates plan
   - **Iteration 2** (if needed):
     - Process repeats until `FeedBack_Agent` returns `"APPROVED"`
     - `Refiner_Agent` calls `exit_loop` to terminate

4. **Output**: Final approved weekly meal plan with structured nutritional information

---

## Key Features

✅ **Multi-Agent Collaboration**: Specialized agents work together to handle complex meal planning  
✅ **Iterative Refinement**: Automated quality assurance through feedback loops  
✅ **Dietary Constraint Handling**: Respects allergies, dietary preferences, and health goals  
✅ **Structured Output**: Consistent JSON format for easy integration  
✅ **Session Persistence**: Maintains user context across conversations  
✅ **Error Handling**: Graceful fallbacks for missing data  
✅ **Memory Optimization**: Event compaction reduces memory footprint  

---

## Project Structure

```
Nutrition_Coach_Agent/
├── agent/
│   └── agent.py                 # Main entry point, root agent setup
├── sub_agents/
│   ├── MealPlannerAgent.py      # Initial meal plan generation
│   ├── FoodAgent.py             # Food nutritional data retrieval
│   ├── RecipeAgent.py           # Recipe information retrieval
│   ├── FeedBackAgent.py         # Plan quality evaluation
│   ├── RefinerAgent.py          # Plan refinement based on feedback
│   └── LoopAgent.py             # Iterative refinement loop
├── tools/
│   ├── FoodDBTool.py            # Food database query tool
│   ├── RecipeTool.py            # Recipe database query tool
│   ├── UserInfo.py              # User information management
│   └── ExitLoopTool.py          # Loop termination control
├── data/
│   └── data.py                  # Food and recipe databases
├── configs/
│   └── config.py                # Configuration (model, retry settings)
├── images/
│   └── Agent_Architecture_V3.png # Architecture diagram
├── requirements.txt              # Python dependencies
└── README.md                    # This file
```

---

## Getting Started

1. **Environment Setup**:
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Set environment variables
    MODEL_NAME="your-gemini-model-name"
    GOOGLE_API_KEY="your-google-api-key"
   ```

2. **Run the Agent**:
   ```bash
   python agent/agent.py
   ```

3. **Customize**:
   - Modify `data/data.py` to add more foods/recipes
   - Adjust `configs/config.py` for model and retry settings
   - Update agent instructions in respective agent files

---

## Future Enhancements

- Integration with external nutrition APIs (USDA FoodData Central, etc.)
- Real-time recipe fetching from recipe APIs
- Meal plan export to various formats (PDF, CSV, JSON)
- User preference learning over time
- Integration with fitness tracking apps
- Multi-user support with enhanced session management
