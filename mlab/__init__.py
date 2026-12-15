"""mlab - the 8 MLP lab programs.

    from mlab import mlp
    mlp(1)      # print program 1
    mlp()       # menu
    out(1)      # expected output of program 1 (from mlab import out)
"""
import sys
from .programs import PROGRAMS

__version__ = "2.0.0"
__all__ = ["mlp", "out"]


def mlp(n=None):
    """mlp(1) prints program 1. mlp() opens the menu."""
    if n is None:
        return _menu()
    p = PROGRAMS.get(int(n))
    if p is None:
        print("Choose a program from 1 to 8.")
        return
    print(f"# Program {int(n)} - {p['title']}")
    print(p["code"], end="")


def out(n):
    """out(1) prints the expected output of program 1."""
    p = PROGRAMS.get(int(n))
    if p is None:
        print("Choose a program from 1 to 8.")
        return
    print(f"# Program {int(n)} - expected output")
    print(p["output"], end="")


def _menu():
    while True:
        print()
        print("=" * 50)
        for n, p in PROGRAMS.items():
            print(f" {n}. {p['title']}")
        print(" 0. Exit")
        print("=" * 50)
        try:
            c = input("Enter program number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if c in ("0", ""):
            return
        if c.isdigit() and int(c) in PROGRAMS:
            print()
            mlp(c)
        else:
            print("Type a number from 1 to 8.")


def main():
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        mlp(sys.argv[1])
    else:
        mlp()
