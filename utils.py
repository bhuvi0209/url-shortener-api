import random
import string
 
 
def generate_short_code(length: int = 6) -> str:
    """
    Generates a random string like 'aZ9kD1' using letters (upper + lower) and digits.
    62 possible characters ^ 6 length = 56+ billion combinations,
    so collisions are rare -- but main.py still checks the DB before saving,
    just in case, and retries if needed.
    """
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=length))
 