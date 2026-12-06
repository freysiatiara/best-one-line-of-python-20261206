"""Write one surprising, useful line of Python to the output file.

The entry: an anonymous recursive lambda that flattens arbitrarily
nested lists by passing itself to itself -- no name, no loop, no import.
"""
import ast
import os

ENTRY = "print((lambda g:g(g,[1,[2,[3,4],5],6]))(lambda s,x:[y for i in x for y in(s(s,i)if isinstance(i,list)else[i])]))"


def resolve_output_path():
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 500:
        raise ValueError("ENTRY must be exactly one line of 1-500 characters")
    try:
        ast.parse(ENTRY)
    except SyntaxError as exc:
        raise ValueError("ENTRY is not valid Python: %s" % exc) from exc
    path = resolve_output_path()
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(fallback, 0o644)


if __name__ == "__main__":
    main()
