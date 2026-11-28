from functools import wraps

def only_admin(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role != "admin":
            print("acess is denaid")
        else:
            return func(user_role)
    return wrapper

@only_admin
def acess(role):
    print("acess is granted for stall")

acess("user")
acess("admin")
