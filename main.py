def greet_user(name, greeting="Hello"):
    message = f"{greeting}, {name}!"
    return message


def add_items(item, items=[]):
    items.append(item)
  return items


def check_status(code):
    if code == 200:
        return "OK"
    elif code == 404:
        return "Not Found"
    return "Other"


if __name__ == "__main__":
    print(greet_user("Mohit"))
    print(add_items("apple"))
    print(check_status(200))