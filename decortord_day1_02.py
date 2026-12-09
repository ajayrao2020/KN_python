from functools import wraps


def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Starting {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}.")
        return result

    return wrapper


@log_action
def count_students(class_name):
    students_by_class = {
        "10A": ["Ajay", "Alan"],
        "10B": ["Priya"],
    }
    return len(students_by_class.get(class_name, []))


count = count_students(class_name="10A")
print(f"Students found: {count}")