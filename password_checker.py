password = input("Enter a password to test: ")
if len(password) < 8 :
    print("Weak: Use at least 8 characters.")
elif password.isalpha() or password.isdigit():
    print("Medium:Mix letters and number.")
else:
    print("Strong: Good mix!")    
    