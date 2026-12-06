# text-file-encoding-fixer

## The problem
A text file saved in an old encoding (like Windows-1252) shows broken characters when you open it in a modern editor.

## What it does
Detects a text file's encoding (UTF-8, Windows-1252, or ISO-8859-1) and converts it to UTF-8. Files that are already UTF-8 are left alone. By default it writes a new `.utf8.txt` file; `--in-place` overwrites the original.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 text-file-encoding-fixer.py <file> [more files...] [--in-place]
```

## Examples
```bash
python3 text-file-encoding-fixer.py notes.txt
python3 text-file-encoding-fixer.py *.txt --in-place
```

## Example output
```
notes.txt: windows-1252 -> UTF-8 (notes.txt.utf8.txt)
```

## License
MIT
