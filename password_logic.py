import string
import random
import math

def analyze_password(password: str) -> dict:
    score = 0

    # Character checks
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    if len(password) >= 8:
        score += 2
    if has_upper:
        score += 2
    if has_lower:
        score += 2
    if has_digit:
        score += 2
    if has_special:
        score += 2

    # Strength mapping (FIXED)
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Moderate"
    elif score <= 8:
        strength = "Strong"
    else:
        strength = "Very Strong"

    # Crack time estimation (REALISTIC)
    charset = 0
    if has_lower:
        charset += 26
    if has_upper:
        charset += 26
    if has_digit:
        charset += 10
    if has_special:
        charset += 32

    if charset == 0:
        charset = 1

    entropy = len(password) * math.log2(charset)

    # Approx guesses/sec (offline attack)
    guesses_per_sec = 1e9
    seconds = (2 ** entropy) / guesses_per_sec

    # Human-readable crack time
    if seconds < 60:
        crack_time = "Seconds"
    elif seconds < 3600:
        crack_time = "Minutes"
    elif seconds < 86400:
        crack_time = "Hours"
    elif seconds < 31536000:
        crack_time = "Days"
    elif seconds < 315360000:
        crack_time = "Years"
    else:
        crack_time = "Centuries"

    return {
        "score": score,
        "strength": strength,
        "crack_time": crack_time
    }


def generate_password(options: dict) -> str:
    chars = ""

    if options.get("upper"):
        chars += string.ascii_uppercase
    if options.get("lower"):
        chars += string.ascii_lowercase
    if options.get("digits"):
        chars += string.digits
    if options.get("special"):
        chars += string.punctuation

    length = int(options.get("length", 12))

    if not chars:
        chars = string.ascii_letters + string.digits

    return "".join(random.choice(chars) for _ in range(length))
