import re

# Check if the domain is a valid IPv4 address
def is_ipv4(ip):
    try:
        parts = ip.strip('[]').split('.')
        if len(parts) != 4:
            return False
        for p in parts:
            if not p.isdigit() or not 0 <= int(p) <= 255:
                return False
        return True
    except:
        return False

# Email validator with all major rules
def validate_email(email):
    # Rule 8: Max length = 254
    if len(email) > 254:
        return False

    # Rule 10 + Rule 1 + Rule 3: Must have only one @
    if email.count('@') != 1:
        return False

    # Rule 20: @ can't be the first character
    if email.startswith('@'):
        return False

    local, domain = email.split('@')

    # Rule 12: Local max 64 characters
    if len(local) > 64:
        return False

    # Rule 5: Local can't start or end with .
    if local.startswith('.') or local.endswith('.'):
        return False

    # Rule 17: No consecutive punctuation like ".."
    if '..' in email or '--' in email or '__' in email or '..' in local or '..' in domain:
        return False

    # Rule 11: No spaces allowed
    if ' ' in email:
        return False

    # Rule 13: Icon characters not allowed
    if re.search(r'[^\x00-\x7F]', email):
        return False

    # Rule 14: Underscore not allowed in domain part
    if '_' in domain:
        return False

    # Rule 6: Domain must contain a dot
    if '.' not in domain:
        return False

    # Rule 16: TLD (last part after .) must be at least 2 characters
    if len(domain.split('.')[-1]) < 2:
        return False

    # Rule 7: TLD must be valid (using regex)
    if not re.match(r"^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", domain):
        return False

    # Rule 9: @ must be more than 6 characters from end
    if len(email) - email.index('@') <= 6:
        return False

    # Rule 19: Must have dot separating domain and local
    if '.' not in domain:
        return False

    # Rule 21: Hyphens can’t be first or last character
    if domain.startswith('-') or domain.endswith('-'):
        return False

    # Rule 25: If domain is IPv4, check if valid
    if domain.startswith('[') and domain.endswith(']'):
        if not is_ipv4(domain):
            return False
    elif re.match(r'^\d+\.\d+\.\d+\.\d+$', domain):
        if not is_ipv4(domain):
            return False
    elif '[' in domain or ']' in domain:
        return False  # Invalid brackets

    # Rule 18: Can’t have only punctuation
    if re.fullmatch(r'\W+', email):
        return False

    # Rule 22: Uppercase letters allowed

    # Final Regex Pattern for structure
    pattern = r"(^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~.-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$)"
    if not re.match(pattern, email):
        return False

    return True

# MAIN FUNCTION
def main():
    try:
        with open("input.txt", "r") as file:
            emails = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print("Error: 'input.txt' not found in the project folder.")
        return

    with open("output.txt", "w", encoding="utf-8") as output:
        for email in emails:
            result = "VALID" if validate_email(email) else "INVALID"
            print(f"{email} --> {result}")
            output.write(f"{email} --> {result}\n")

# Run the main function
if __name__ == "__main__":
    main()
