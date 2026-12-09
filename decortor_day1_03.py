from functools import wraps


def announce(message):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(message)
            return func(*args, **kwargs)

        return wrapper

    return decorator


@announce("Loading student records...")
def show_students(class_name):
    print(f"Showing students from {class_name}")


show_students("10A")