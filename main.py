def greet(name):
    return f"Hello, {name}! Welcome to Git."


def calculate_sum(a, b):
    return a + b


def main():
    name = "Developer"
    message = greet(name)
    print(message)

    result = calculate_sum(10, 20)
    print("Sum:", result)

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    main()