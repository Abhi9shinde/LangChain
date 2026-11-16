# from langchain_community.tools import tool

# #USING TOOL DECORATOR
# @tool
# def multiply(a: int, b: int) -> int:
#     """Multiply two numbers"""
#     return a * b

# result = multiply.invoke({"a": 3, "b": 4})
# print(result)  # Output: 12
# print(multiply.name)
# print(multiply.description)
# print(multiply.args)


# # USING STRUCTUREDTOOL AND PYDANTIC
# from langchain_community.tools import StructuredTool
# from pydantic import BaseModel, Field


# class MultiplyInput(BaseModel):
#     a: int = Field(required=True, description="The first number to multiply")
#     b: int = Field(required=True, description="The second number to multiply")


# def multiply(a: int, b: int) -> int:
#     """Multiply two numbers"""
#     return a * b


# multiply_tool = StructuredTool.from_function(
#     func=multiply,
#     name="multiply",
#     description="Multiply two numbers",
#     args_schema=MultiplyInput,  # pydantic class
# )

# result = multiply_tool.invoke({"a": 3, "b": 4})
# print(result)  # Output: 12

# USING BASETOOL CLASS
from langchain_community.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class MultiplyInput(BaseModel):
    a: int = Field(required=True, description="The first number to multiply")
    b: int = Field(required=True, description="The second number to multiply")


class MultiplyTool(BaseTool):
    name: str = "multiply"
    description: str = "Multiply two numbers"
    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self, a: int, b: int) -> int:
        """Multiply two numbers"""
        return a * b


multiply_tool = MultiplyTool()
result = multiply_tool.invoke({"a": 3, "b": 4})
print(result)  # Output: 12
