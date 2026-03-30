import random
import string

def create_secure_password():
    print("--- Custom Password Architect ---")
    
    
    try:
        length = int(input("Enter desired password length: "))
        if length < 6:
            print("Aim for 12+ or more.")
    except ValueError:
        print("Invalid input Please enter a number.")
        return

    
    lowers = string.ascii_lowercase
    uppers = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*"

    
    all_chars = lowers + uppers + digits + symbols

    
    password_list = random.choices(all_chars, k=length)
    
    
    random.shuffle(password_list)
    
    
    final_password = "".join(password_list)
    
    print(f"\nYour generated password is: {final_password}")

if __name__ == "__main__":
    create_secure_password()