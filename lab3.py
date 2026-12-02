
import doctest


def reverse_words(text):
    """
    Reverse letters in each word while keeping non-letter characters
    in their original positions.

    >>> reverse_words("abcd")
    'dcba'
    >>> reverse_words("abcd efgh")
    'dcba hgfe'
    >>> reverse_words("")
    ''
    >>> reverse_words("a1bcd efg!h")
    'd1cba hgf!e'
    >>> reverse_words(123)
    Traceback (most recent call last):
    ...
    TypeError: text must be a string
    >>> reverse_words("hello мир")
    Traceback (most recent call last):
    ...
    ValueError: text must contain only ASCII characters
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if not text.isascii():
        raise ValueError("text must contain only ASCII characters")

    result = []
    word = []

    def process_word(word):
        letters = [
            char for char in word
            if ('a' <= char <= 'z') or ('A' <= char <= 'Z')
        ]

        reversed_letters = iter(letters[::-1])

        return ''.join(
            next(reversed_letters)
            if ('a' <= char <= 'z') or ('A' <= char <= 'Z')
            else char
            for char in word
        )

    for char in text:
        if char.isspace():
            result.append(process_word(word))
            result.append(char)
            word = []
        else:
            word.append(char)

    result.append(process_word(word))

    return ''.join(result)


def main():
    doctest.testmod(verbose=True)

    text = input("\nEnter text: ")

    try:
        result = reverse_words(text)
        print("Reversed text:", result)

    except (TypeError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
