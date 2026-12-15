# Test results

Command:

```sh
python3 -P -s ~/workspace/makefun-deploy-friday3/main.py /tmp/friday3-out
```

Output:

```text
Pushed a photo-backup fix Friday; by Sunday Grandma had liked 37 screenshots in the family album — including 'how to delete these.'
131 characters
```

Verification of `/tmp/friday3-out/entry.txt`:

- UTF-8 decodes cleanly.
- Exactly 1 line.
- 131 characters excluding the trailing newline (gate: 1-140).
- 134 bytes including the trailing newline (the em dash is 3 bytes).
- Standard library only; no imports beyond `sys` and `pathlib`.
