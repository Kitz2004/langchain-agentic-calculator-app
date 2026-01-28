from tools import add_tool, subtract_tool, multiply_tool, divide_tool

TOOL_MAP = {
    "add": add_tool,
    "subtract": subtract_tool,
    "multiply": multiply_tool,
    "divide": divide_tool,
}

def execute_step(op, a, b):
    tool = TOOL_MAP.get(op)
    if not tool:
        raise ValueError(f"Invalid operation: {op}")

    # StructuredTool expects dict input
    return tool.invoke({"a": a, "b": b})
