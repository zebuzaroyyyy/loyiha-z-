def greet(name):
    return f"Salom, {name}!"


def main():
    user_name = input("Ismingizni kiriting: ")
    message = greet(user_name)
    print(message)


if __name__ == "__main__":
    main()