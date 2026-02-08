import requests
import psutil

# Dictionary of state capitals 
STATE_CAPITALS = {
    "Oregon": "Salem",
    "Washington": "Olympia",
    "Idaho": "Boise",
    "California": "Sacramento",
    "Nevada": "Carson City",
    "Utah": "Salt Lake City"
}

def is_divisible_by_five(number):
    """Return True if the number is divisible by 5."""
    return number % 5 == 0

def capital_if(state):
    """Return the capital using if/elif statements."""
    state = state.lower()

    if state == "oregon":
        return "Salem"
    elif state == "washington":
        return "Olympia"
    elif state == "idaho":
        return "Boise"
    elif state == "california":
        return "Sacramento"
    elif state == "nevada":
        return "Carson City"
    elif state == "utah":
        return "Salt Lake City"
    else:
        return "Unknown state"

def capital_dict(state):
    """Return the capital using a dictionary lookup."""
    # Normalize input so dictionary lookup works
    state = state.capitalize()
    return STATE_CAPITALS.get(state, "Unknown state")

def capital_match(state):
    """Return the capital using match/case."""
    # Normalize input to match dictionary keys
    state = state.capitalize()

    match state:
        case "Oregon":
            return "Salem"
        case "Washington":
            return "Olympia"
        case "Idaho":
            return "Boise"
        case "California":
            return "Sacramento"
        case "Nevada":
            return "Carson City"
        case "Utah":
            return "Salt Lake City"
        case _:
            return "Unknown state"

def pool_admission(age):
    """Return the pool admission price based on age."""
    if age < 2:
        return 0
    elif age < 12:
        return 3
    elif age <= 60:
        return 6
    else:
        return 4

def count_hugo():
    """Return how many times 'Hugo' appears on gohugo.io."""
    url = "https://gohugo.io"
    response = requests.get(url)
    html = response.text
    return html.count("Hugo")

def count_processes():
    """Return the number of running processes."""
    return len(psutil.pids())

def main_function():
    number = int(input("Enter a number: "))
    if is_divisible_by_five(number):
        print(f"{number} is divisible by 5")
    else:
        print(f"{number} is NOT divisible by 5")

    state = input("Enter a state name: ")
    print("If/elif:", capital_if(state))
    print("Dictionary:", capital_dict(state))
    print("Match/case:", capital_match(state))

    age = int(input("Enter age: "))
    print(f"Pool admission price: ${pool_admission(age)}")

    hugo_count = count_hugo()
    print(f'The substring "Hugo" appears {hugo_count} times on https://gohugo.io.')

    print(f"Number of running processes: {count_processes()}")

if __name__ == "__main__":
    main_function()