"""Small helpers for describing a chunk of text."""


def count_lines(text):
    """Return the number of lines in *text*.

    An empty string has no lines, and a trailing newline terminates the
    final line rather than starting a new one.
    """
    return len(text.splitlines())


def count_words(text):
    """Return the number of whitespace-separated words in *text*."""
    return len(text.split())


def count_chars(text, include_whitespace=True):
    """Return the number of characters in *text*."""
    if include_whitespace:
        return len(text)
    return len("".join(text.split()))


def summarize(text):
    """Return a dict of all statistics for *text*."""
    return {
        "lines": count_lines(text),
        "words": count_words(text),
        "chars": count_chars(text),
        "chars_no_spaces": count_chars(text, include_whitespace=False),
    }
