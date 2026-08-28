# textstats

A tiny, dependency-free Python module for counting lines, words, and characters
in a string.

## Usage

```python
import textstats

textstats.count_lines("a\nb\nc")     # 3
textstats.count_words("the quick brown fox")  # 4
textstats.count_chars("a b")         # 3
textstats.count_chars("a b", include_whitespace=False)  # 2

textstats.summarize("hello world")
# {'lines': 1, 'words': 2, 'chars': 11, 'chars_no_spaces': 10}
```

## Running the tests

```
python -m unittest discover
```
