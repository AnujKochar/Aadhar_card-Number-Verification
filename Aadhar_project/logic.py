def verify_aadhar_number(num):
    """
    Checks if the Aadhar number is valid.
    Returns: (is_valid (bool), message (str))
    """
    # Checking 1: Is it empty or None?
    if not num:
        return False, "Input is empty"

    # Checking 2: Is it a number?
    if not num.isdecimal():
        return False, "Invalid: Contains non-numeric characters"
    
    # Checking 3: Length must be 12
    if len(num) != 12:
        return False, f"Invalid: Length is {len(num)}, required only 12"
    
    # Checking 4: Should not start with 0 or 1
    if num.startswith('0') or num.startswith('1'):
        return False, "Invalid: Aadhar Number cannot start with 0 or 1"
    
    # If all pass
    return True, "Valid Aadhar Number"