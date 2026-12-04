def log_function_call(func):
    def wrapper():
        print("Function Started")

        func()

        print("Function Finished")

    return wrapper


@log_function_call
def greet():
    print("Hello! I am learning Python Decorators.")


greet()