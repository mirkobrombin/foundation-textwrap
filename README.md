# textwrap

Texts broken into lines for terminals and mails, for Foundation programs.

- `Wrap` returns the lines of a text and `Fill` one text with line breaks. Lines have at most the columns that you ask
  for, and words that are longer are cut.
- `NewLayout` returns a `Layout` with more to choose: `First` and `Rest` stand before the lines, for lists and hanging
  indents, `Breaks` tells whether long words are cut, and `Even` makes the lines about as long as each other instead
  of filling each one.
- `Indent` puts something before every line, and `Dedent` takes away the blanks that all lines start with.
- `Shorten` brings a text into one line, with a mark for the words that have no room.

Columns are those of a terminal: Chinese, Japanese and Korean letters and emoji take two, and marks none. Lines also
end after the hyphen of a word, and between Chinese or Japanese letters, but no line starts with a full stop or ends
with an open bracket.

## Use

```
dependency textwrap ^0.1.0 registry foundation
```

```foundation
import textwrap

fn listed(item String) String {
    var layout = textwrap.NewLayout(72)
    layout.First = "- "
    layout.Rest = "  "
    layout.Fill(item)
}
```

The tests compare 1800 random texts with the module of the same name of Python, and the lines of `Even` with the best
of all ways to break the text. `gen/main.py` writes them.

## License

MIT OR Apache-2.0.
