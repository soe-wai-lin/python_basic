
# def greet_user():
#     """Display a simple greeting."""
#     print("Hello!")

# greet_user()

# def greet_user(username):
#     """Display a simple greeting."""
#     print(f"Hello! {username.title()}")

# greet_user("soewailin")


##Positional Argument
# def describe_pet(animal_type, pet_name):
#     """Display information about pet."""
#     print(f"\nI have {animal_type}")
#     print(f"My {animal_type} is {pet_name}")

# describe_pet("dog", "puppy")

##Multiple function Calls
# def describe_pet(animal_type, pet_name):
#     """Display information about pet."""
#     print(f"\nI have {animal_type}")
#     print(f"My {animal_type} is {pet_name}")

# describe_pet("dog", "puppy")
# describe_pet("cat", "pussy")

# ## Keywords Argument
# def describe_pet(animal_type, pet_name):
#     """Display information about pet."""
#     print(f"\nI have a {animal_type}")
#     print(f"My {animal_type}'s name is {pet_name}")

# describe_pet(animal_type="dog", pet_name="puppy")
# describe_pet(animal_type="cat", pet_name="pussy")


# ## Default Values
# def describe_pet(animal_type, pet_name='puppy'):
#     """Display information about pet."""
#     print(f"\nI have a {animal_type}")
#     print(f"My {animal_type}'s name is {pet_name}")

# describe_pet(animal_type="dog")
# describe_pet(animal_type="cat")

## Returning Value
# def get_formatted_name(first_name, last_name):
#     """Return a full name, neatly formatted."""
#     full_name = f"{first_name} {last_name}"
#     return full_name.title()

# musician = get_formatted_name('soewai', 'lin')
# print(musician)

## Returning Dictionary
# def build_person(first_name, last_name, age=None):
#     """Return a dictionary of information about a person"""
#     person = {'first': first_name, 'last': last_name}

#     if age:
#         person['age'] = age

#     return person

# musician = build_person('soe', 'wailin', age=27)
# print(musician)

## This is an infinite loop!

while True:
    print("\nPlease tell me your name:")
    f_name = input("First name: ")
    l_name = input("Last name: ")

    formatted_name = formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")


