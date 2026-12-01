from collections.abc import Callable


def greet() -> str:
    return "Hello, Python!"


def square(number: int) -> int:
    return number ** 2


def cube(number: int) -> int:
    return number ** 3


def calculate(number: int, operation: Callable[[int], int]) -> int:
    return operation(number)


def add(a: int, b: int) -> int:
    return a + b


def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


operations: dict[str, Callable[[int, int], int]] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
}


def calculate_operation(operation_name: str, a: int, b: int) -> int:
    operation = operations.get(operation_name)
    if operation is None:
        raise ValueError(f"Unknown operation: {operation_name!r}")
    return operation(a, b)



def increment(number: int) -> int:
    return number + 1


def apply_twice(number: int, operation: Callable[[int], int]) -> int:
    return operation(operation(number))


def main() -> None:
    greet_func = greet
    print(greet_func())

    print(calculate(3, square))  
    print(calculate(3, cube))

    print(calculate_operation("add", 10, 5))      
    print(calculate_operation("subtract", 10, 5)) 
    print(calculate_operation("multiply", 10, 5))

    print(apply_twice(5, increment))


if __name__ == "__main__":
    main()