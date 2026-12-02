OPENING_BRACKETS = {
    "(": ")",
    "{": "}",
    "<": ">"
}

CLOSING_BRACKETS = {
    ")": "(",
    "}": "{",
    ">": "<"
}

def validate_brackets(text):
    stack = []
    errors = []

    for position, symbol in enumerate(text):
        if symbol in OPENING_BRACKETS:
            stack.append((symbol, position))

        elif symbol in CLOSING_BRACKETS:
            if stack and stack[-1][0] == CLOSING_BRACKETS[symbol]:
                stack.pop()
            else:
                errors.append(position)

    for symbol, position in stack:
        errors.append(position)

    if errors:
        positions = ", ".join(str(position) for position in errors)
        raise ValueError(
            f"Дужки незбалансовані на позиціях {positions}"
        )

    return True

def highlight_errors(text):
    try:
        validate_brackets(text)
        return text, ""
    except ValueError as error:
        positions = error.args[0].split("позиціях ")[-1]
        positions = [int(position) for position in positions.split(", ")]

        markers = [
            "^" if index in positions else " "
            for index in range(len(text))
        ]

        return text, "".join(markers)
