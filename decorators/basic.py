from functools import wraps

def my_decorators(func):
    @wraps(func)
    def wrapper():
        print("before the function call")
        func()
        print("after the function execution")
    return wrapper

@my_decorators
def greet():
    print("hello nice to meet you")

greet()
print(greet.__name__)