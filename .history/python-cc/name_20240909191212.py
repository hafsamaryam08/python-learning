# Changing Case in a String with Methods
name = "hafsa maryam"
print(name.title())
print(name.upper())
print(name.lower())


# Using Variables in Strings
# f is for format and the strings are called f-strings
first_name = "hafsa"
last_name = "maryam"
full_name = f"hello {first_name} {last_name}!"
print(full_name.title())
# or
full_name = f"{first_name} {last_name}"
print(f"Hello {full_name.title()}!")
# or
full_name = f"{first_name} {last_name}"
greet = f"hello {full_name}!"
print(greet.title())

print(f"hello {full_name}!")


# Adding Whitespace to Strings with Tabs or Newlines
print("Python:")
print("\tcrash course")
print("Courses\n1. DSA\n2. OOP\n3. PF")


# Stripping Whitespace
favorite_language = ' python ' 
print(favorite_language.rstrip())
print(favorite_language.lstrip())
print(favorite_language.strip())