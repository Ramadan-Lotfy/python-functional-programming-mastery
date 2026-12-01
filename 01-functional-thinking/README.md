# Phase 01 — Functional Thinking

## Lesson 1.1: Imperative vs Declarative Programming

### Learning Objectives

Understand the difference between imperative and declarative programming and learn how to express data transformations using Python list comprehensions.

### 1. Imperative Programming

Imperative programming describes **how to perform a task** through explicit instructions.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]
result = []

for number in numbers:
    if number % 2 == 0:
        result.append(number * 2)
```

Key characteristics:
- Explicit iteration.
- Step-by-step instructions.
- Manual result collection.
- Explicit state modification.

### 2. Declarative Programming

Declarative programming describes **what result we want** rather than specifying every execution step.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

result = [
    number * 2
    for number in numbers
    if number % 2 == 0
]
```

Key characteristics:
- Expresses the desired transformation.
- Uses comprehensions and other declarative constructs.
- Reduces explicit control flow.
- Often improves readability.

### 3. Important Python Concepts

#### List Comprehensions

General syntax:

```python
[expression for item in iterable if condition]
```

Components:

- `expression`: What to do with each selected element.
- `item`: Current element.
- `iterable`: Collection being processed.
- `condition`: Optional filtering condition.

#### Filtering and Transformation

Filtering selects elements that satisfy a condition.

Transformation produces new values from selected elements.

Both operations can be combined in one list comprehension.

### 4. Practical Exercises

#### Exercise 1 — Transform Numbers

Filter even numbers and multiply each by two.

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

doubled_evens = [
    num * 2
    for num in numbers
    if num % 2 == 0
]
```

Expected output:

```python
[4, 8, 12, 16, 20]
```

#### Exercise 2 — Filter Employees

Select employees earning at least 5000.

```python
high_earners = [
    employee["name"]
    for employee in employees
    if employee["salary"] >= 5000
]
```

Expected output:

```python
["Ahmed", "Mohamed", "Omar"]
```

#### Exercise 3 — Calculate Discounted Prices

Apply a 10% discount to all prices.

```python
DISCOUNT = 0.10

discounted_prices = [
    round(price * (1 - DISCOUNT))
    for price in prices
]
```

Expected output:

```python
[90, 180, 270, 360, 450]
```

#### Exercise 4 — Employee Salary Processing

Select IT employees earning at least 5000 and return their names in uppercase.

```python
result = [
    employee["name"].upper()
    for employee in employees
    if employee["salary"] >= 5000
    and employee["department"] == "IT"
]
```

Expected output:

```python
["AHMED", "OMAR"]
```

### 5. Key Takeaways

- Imperative programming focuses on how to perform operations.
- Declarative programming focuses on the desired result.
- List comprehensions provide a concise declarative approach.
- Filtering and transformation can be combined.
- Declarative syntax does not automatically mean functional programming.
- Avoid unnecessary mutation of existing collections.

### 6. Completion Checklist

- [x] Understand imperative programming.
- [x] Understand declarative programming.
- [x] Compare both approaches.
- [x] Practice list comprehensions.
- [x] Combine multiple filtering conditions.
- [x] Transform collection elements.
- [ ] Complete Lesson 1.2 — What Is Functional Programming?

---

## Lesson 1.2: What Is Functional Programming?

### Core Concepts

#### 1. Pure Functions
A pure function:
- Always returns the same output for the same input.
- Does not produce observable side effects.
- Does not depend on mutable external state.

#### 2. Immutability
Instead of modifying existing data, create and return new data.

Example:

```python
def add_product(products, new_product):
    return [*products, new_product]
```

The original list remains unchanged.

#### 3. Functions as First-Class Citizens
Functions are values in Python. They can be:
- Assigned to variables.
- Passed as arguments.
- Returned from other functions.
- Stored in collections.

#### 4. Higher-Order Functions
A higher-order function accepts another function as an argument or returns a function.

```python
def execute_operation(operation, a, b):
    return operation(a, b)
```

#### 5. Closures
A closure is an inner function that retains access to variables from its enclosing scope.

```python
def create_multiplier(factor):
    def multiplier(number):
        return number * factor
    return multiplier
```

#### 6. Function Composition
Composition combines functions to create a larger operation.

```python
def process(number):
    return double(add_one(number))
```

Here, `add_one` executes before `double`.

### Exercises Completed

- [x] Pass functions as arguments.
- [x] Return functions from other functions.
- [x] Create a new list without modifying the original.
- [x] Compose multiple functions.

### Key Takeaways

- Functions are objects in Python.
- Higher-order functions enable reusable behavior.
- Closures preserve access to enclosing variables.
- Immutability helps avoid unintended modifications.
- Function composition builds larger operations from smaller functions.

## Lesson 1.3: Functions as First-Class Citizens

### Learning Objectives

Understand how Python treats functions as ordinary objects and how to use functions as data.

### 1. Function References vs Function Calls

A function reference points to the function object without executing it.

```python
def greet() -> str:
    return "Hello, Python!"

greet_func = greet

print(greet_func())
```

- `greet` references the function.
- `greet()` executes the function.
- `greet_func` references the same function object.

### 2. Functions as Callbacks

A callback is a function passed as an argument to another function.

```python
from collections.abc import Callable

def calculate(
    number: int,
    operation: Callable[[int], int]
) -> int:
    return operation(number)
```

Example:

```python
calculate(3, square)  # 9
calculate(3, cube)    # 27
```

### 3. Storing Functions in Dictionaries

Functions can be stored in dictionaries to create dispatch tables.

```python
operations = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
}
```

The selected function can be called dynamically:

```python
operation = operations.get("add")

if operation is None:
    raise ValueError("Unknown operation")

result = operation(10, 5)
```

This pattern is useful for command handlers, operation registries, and configurable application behavior.

### 4. Callable Type Hints

Python provides `Callable` to describe function parameters.

```python
from collections.abc import Callable

def apply_twice(
    number: int,
    operation: Callable[[int], int]
) -> int:
    return operation(operation(number))
```

`Callable[[int], int]` means:
- Accepts one integer argument.
- Returns an integer.

### 5. Applying Functions Repeatedly

Functions can be composed by passing the result of one function into another.

```python
def increment(number: int) -> int:
    return number + 1

def apply_twice(
    number: int,
    operation: Callable[[int], int]
) -> int:
    return operation(operation(number))

apply_twice(5, increment)  # 7
```

### Exercises Completed

- [x] Assign a function to another variable and call it.
- [x] Pass functions as callback arguments.
- [x] Store functions in a dictionary.
- [x] Handle unknown operation names with `ValueError`.
- [x] Use `Callable` type hints.
- [x] Apply a function repeatedly.

### Key Takeaways

- Functions are first-class objects in Python.
- A function reference is different from a function call.
- Callbacks allow behavior to be passed into other functions.
- Dictionaries can map operation names to functions.
- `Callable` provides useful type information for function parameters.
- Higher-order functions make behavior reusable and configurable.

