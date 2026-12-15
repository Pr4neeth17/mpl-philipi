"""mlplab - the 8 MLP lab programs, offline.

    import mlplab
    mlplab.menu()        # list the 8 programs
    mlplab.show(1)       # print the code of program 1
    mlplab.output(1)     # print its expected output
    mlplab.write(1)      # save it as program1.py in the current folder
    mlplab.write_all()   # save all 8
    mlplab.run(1)        # run it (plots open in windows)
    mlplab.code(1)       # the code as a string (in Jupyter: exec(mlplab.code(1)))

Terminal: python -m mlplab | python -m mlplab show 1 | output 1 | write 1 | run 1 | all
"""
import os, subprocess, sys
from .programs import PROGRAMS

__version__ = "1.1.0"
_LINE = "-" * 60


def _get(n):
    try:
        return int(n), PROGRAMS[int(n)]
    except (ValueError, KeyError):
        raise SystemExit(f"No program {n!r}. Choose 1 to 8.")


def menu():
    print("MLP lab programs")
    print(_LINE)
    for n, p in PROGRAMS.items():
        print(f"{n}. {p['title']}")
    print(_LINE)
    print("mlplab.show(n)  mlplab.output(n)  mlplab.write(n)  mlplab.run(n)  mlplab.write_all()")


def code(n):
    return _get(n)[1]["code"]


def show(n):
    n, p = _get(n)
    print(f"# Program {n} - {p['title']}")
    print(p["code"], end="")


def output(n):
    n, p = _get(n)
    print(f"Program {n} - expected output (plots not shown)")
    print(_LINE)
    print(p["output"], end="")


def write(n, folder="."):
    n, p = _get(n)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"program{n}.py")
    with open(path, "w", newline="\n") as fh:
        fh.write(p["code"])
    print("wrote", path)
    return path


def write_all(folder="."):
    for n in PROGRAMS:
        write(n, folder)


def run(n):
    n, p = _get(n)
    folder = write(n, f"mlplab_program{n}")
    subprocess.run([sys.executable, os.path.basename(folder)], cwd=os.path.dirname(folder))


def interactive():
    """Show a menu, print the chosen program, repeat. 0 exits."""
    while True:
        print()
        print("=" * 60)
        for n, p in PROGRAMS.items():
            print(f" {n}. {p['title']}")
        print(" 0. Exit")
        print("=" * 60)
        try:
            choice = input("Enter program number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if choice in ("0", "q", "exit", ""):
            return
        if choice.isdigit() and int(choice) in PROGRAMS:
            print()
            show(choice)
            print()
            if input("Show expected output? (y/n): ").strip().lower().startswith("y"):
                print()
                output(choice)
        else:
            print("Type a number from 1 to 8.")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        interactive()
        return
    if args[0] in ("menu", "help", "-h", "--help"):
        menu()
        return
    if args[0].isdigit():
        args = ["show"] + args
    cmd, rest = args[0], args[1:]
    if cmd == "all":
        write_all(rest[0] if rest else ".")
        return
    actions = {"show": show, "output": output, "write": write, "run": run}
    if cmd not in actions or not rest:
        raise SystemExit("Usage: python -m mlplab [show|output|write|run] N   (N = 1 to 8)  or  python -m mlplab all")
    actions[cmd](rest[0])
