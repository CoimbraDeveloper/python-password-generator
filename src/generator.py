import random
import string

def generate_password(
    length=10, 
    use_digits=True, 
    use_specials=True, 
    use_lower=True, 
    use_upper=True,
    exclude_chars=""
    ):

    chars = []

    if use_digits:
        chars.extend(string.digits)
    
    if use_specials:
        chars.extend("!@#$%^&*()-_=+[]{};:,.<>?")

    if use_lower:
        chars.extend(string.ascii_lowercase)

    if use_upper:
        chars.extend(string.ascii_uppercase)

    chars = [c for c in chars if c not in exclude_chars]
    
    if not chars:
        raise ValueError("No character set selected!")
    
    return ''.join(random.choice(chars) for _ in range(length))
