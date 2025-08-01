def add_sprinkles(func):
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)
        print("Adding sprinkles on top! 🍦")
    return wrapper


def add_fudge(func):
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)
        print("Adding fudge on top! 🍫")
    return wrapper


@add_sprinkles
@add_fudge
def get_ice_cream(flavour1, flavour2, flavour3):
    print(f"Here's your {flavour1}, {flavour2}, and {flavour3} ice cream! 🍧")


get_ice_cream("Chocolate", "Vanilla", "Strawberry")
