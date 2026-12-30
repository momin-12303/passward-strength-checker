# Password Strength Checker

A simple command-line tool written in Python that checks how strong a password is and gives suggestions to improve it.

## Features

- Rates a password as **Weak**, **Medium**, or **Strong**
- Gives specific suggestions for what is missing
- No external libraries needed, only standard Python
- Short and easy to read, good for learning

## How It Works

The checker runs five tests on the password. Each test passed adds 1 point to the score (maximum 5).

| # | Check | Requirement |
|---|-------|-------------|
| 1 | Length | At least 8 characters |
| 2 | Uppercase | At least one letter from A to Z |
| 3 | Lowercase | At least one letter from a to z |
| 4 | Number | At least one digit from 0 to 9 |
| 5 | Special character | At least one symbol such as `!@#$%^&*` |

### Strength Rating

| Score | Strength |
|-------|----------|
| 0 - 2 | Weak |
| 3 - 4 | Medium |
| 5 | Strong |

## Requirements

- Python 3.6 or newer (uses f-strings)

## Usage

1. Save the code as `password_checker.py`.
2. Run it from your terminal:

```bash
python password_checker.py
```

3. Type a password when asked.

## Example Output

**Weak password**

```
Password Strength Checker
-------------------------
Enter a password to check: abc

Strength: Weak
Suggestions:
- Use at least 8 characters.
- Add at least one uppercase letter.
- Add at least one number.
- Add at least one special character.
```

**Strong password**

```
Password Strength Checker
-------------------------
Enter a password to check: MyP@ssw0rd!

Strength: Strong
This password meets all the basic checks.
```

## Project Structure

```
.
├── password_checker.py   # Main program
└── README.md             # Project documentation
```

## Code Overview

- `check_password(password)` takes a password, returns the strength label and a list of suggestions.
- `main()` asks the user for a password and prints the result.

## Limitations

This tool only checks basic character rules. It does **not**:

- Check against lists of common or leaked passwords (like `Password1!`)
- Detect patterns such as `12345` or `qwerty`
- Measure real entropy

A password can score "Strong" here and still be easy to guess, so use this as a learning project and not as a security guarantee.

## Possible Improvements

- Check against a list of common passwords
- Detect repeated or sequential characters
- Hide the typed password using `getpass`
- Add a graphical interface
- Add unit tests

## License

This project is free to use and modify for learning purposes.
