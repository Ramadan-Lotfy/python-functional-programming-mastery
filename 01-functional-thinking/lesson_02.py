def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def execute_operation(operation, a, b):
    return operation(a,b)


def create_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

def add_product(products, new_product):
    return [*products, new_product]

def add_one(number):
    return number + 1


def double(number):
    return number * 2


def process(number):
    return double(add_one(number))

if __name__ == "__main__":
    print(execute_operation(add, 5, 3))       
    print(execute_operation(multiply, 5, 3)) 

    double = create_multiplier(2)
    triple = create_multiplier(3)

    print(double(5))
    print(triple(5))

    products = ["Laptop", "Mouse"]

    result = add_product(products, "Keyboard")

    print(products)
    print(result)

    print(process(5))