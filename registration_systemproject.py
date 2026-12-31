"""this is my first Project in PYTHON"""
def validate_name(name):
    """Validate that the user's name is at least 3 characters long.

    Args:
        name (str): The candidate user name.

    Returns:
        bool: True if the name meets the length requirement, False otherwise.
    """
    if len(name) >= 3:
        return True
    else:
        return False


def validate_email(email):
    """Check if the email contains both '@' and '.'.

    Args:
        email (str): The candidate email address.

    Returns:
        bool: True if '@' and '.' are both present, False otherwise.
    """
    if '@' in email and '.' in email:
        return True
    else:
        return False


def validate_password(password):
    """Return a list of specific validation issues found in the password.

    Args:
        password (str): The candidate password.

    Returns:
        list[str]: Missing password requirements; empty list if valid.
    """
    errors = []

    if len(password) < 8:
        errors.append("at least 8 characters")
    if not any(char.isupper() for char in password):
        errors.append("at least one uppercase letter")
    if not any(char.isnumeric() for char in password):
        errors.append("at least one digit")

    return errors


def validate_user_data(name, email, password):
    """Validate all user registration fields and raise ValueError with details.

    Args:
        name (str): Candidate user name.
        email (str): Candidate email address.
        password (str): Candidate password.

    Returns:
        bool: True if all validations pass.

    Raises:
        ValueError: If any field fails validation.
    """
    if not validate_name(name):
        raise ValueError("Invalid name: must be at least 3 characters long")
    if not validate_email(email):
        raise ValueError("Invalid email: must contain '@' and '.'")

    password_errors = validate_password(password)
    if password_errors:
        raise ValueError("Invalid password: missing " + ", ".join(password_errors))

    return True

def validate_user_data(name, email, password):
    """Validate all user registration fields and raise ValueError on failure.

    Args:
        name (str): Candidate user name.
        email (str): Candidate email address.
        password (str): Candidate password.

    Returns:
        bool: True if all validations pass.

    Raises:
        ValueError: If name, email, or password fails validation.
    """
    if not validate_name(name):
        raise ValueError("Invalid name: must be at least 3 characters long")
    elif not validate_email(email):
        raise ValueError("Invalid email: must contain '@' and '.'")
    elif not validate_password(password):
        raise ValueError("Invalid password: must be at least 8 characters with an uppercase letter and a digit")
    return True


registered_users = []
failed_registrations = []


def create_user_account(name, email, password):
    """Validate inputs, block duplicate emails, and record active or failed registrations.

    Args:
        name (str): User name.
        email (str): User email address.
        password (str): User password.

    Returns:
        dict | None: Created user dictionary on success, or None if registration fails.
    """
    try:
        if validate_user_data(name, email, password):
            for user in registered_users:
                if user['email'] == email:
                    raise ValueError("Email already exists")
            new_user = {'email': email, 'name': name, 'password': password, 'status': 'active'}
            registered_users.append(new_user)
            return new_user
    except ValueError as e:
        failed_reg = {'email': email, 'error': str(e)}
        failed_registrations.append(failed_reg)
        return None


# Testing
def run_test_registration(test_name, name, email, password):
    """Run a single registration test case and print the outcome and global lists.

    Args:
        test_name (str): Label describing the test scenario.
        name (str): Name passed to account creation.
        email (str): Email passed to account creation.
        password (str): Password passed to account creation.
    """
    result = create_user_account(name, email, password)
    print("---", test_name, "---")
    print("Result:", result)
    print("Registered users:", registered_users)
    print("Failed registrations:", failed_registrations)


run_test_registration("Valid registration", "Dana", "dana@example.com", "Pass1234")
run_test_registration("duplicate email", "Danakama", "dana@example.com", "E3333333e3")
run_test_registration("inValid name", "Da", "da@example.com", "Pass1234")
run_test_registration("inValid email", "Dana", "dana1example.com", "Pass1234")
run_test_registration("week password", "Sana", "Sana@example.com", "123451888")