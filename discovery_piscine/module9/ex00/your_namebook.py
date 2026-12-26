

def array_of_names(persons):
    if not isinstance(persons, dict):
        return []
    full_names = []
    for first_name, last_name in persons.items():
        full_names.append(f"{str(first_name).capitalize()} {str(last_name).capitalize()}")
    return full_names


if __name__ == "__main__":
    persons = {
        "jean": "valjean",
        "grace": "hopper",
        "xavier": "niel",
        "fifi": "brindacier",
    }
    print(array_of_names(persons))