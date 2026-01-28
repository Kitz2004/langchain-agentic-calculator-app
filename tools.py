from langchain.tools import StructuredTool
from pydantic.v1 import BaseModel


class TwoNumbers(BaseModel):
    a: float
    b: float


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


add_tool = StructuredTool.from_function(
    func=add,
    name="add",
    args_schema=TwoNumbers,
    description="Add two numbers"
)

subtract_tool = StructuredTool.from_function(
    func=subtract,
    name="subtract",
    args_schema=TwoNumbers,
    description="Subtract b from a"
)

multiply_tool = StructuredTool.from_function(
    func=multiply,
    name="multiply",
    args_schema=TwoNumbers,
    description="       Multiply two numbers"
)

divide_tool = StructuredTool.from_function(
    func=divide,
    name="divide",
    args_schema=TwoNumbers,
    description="Divide a by b"
)

TOOLS = [add_tool, subtract_tool, multiply_tool, divide_tool]
