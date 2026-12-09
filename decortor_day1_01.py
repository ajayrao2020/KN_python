def log_action(func):
    def wrapper():
        print("Starting...")
        func()
        print("Finished.")

    return wrapper


def show_students():
    print("Students: Ajay, Alan")


show_students = log_action(show_students)
show_students()