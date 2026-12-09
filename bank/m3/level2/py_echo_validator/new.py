def echo_validator(text):
    string = ""
    for char in text:
        if char.isalpha():
            string += char.lower()
    return bool(string) and string == string[::-1]