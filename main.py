from app import add, multiply

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(f"Addition: {add(a, b)}")
    print(f"Multiplication: {multiply(a, b)}")

if __name__ == "__main__":
    main()