"""
Main entry point for the To-Do List Application.
Invokes the command-line interface execution loop.
"""

import sys
from todo_app.cli import run_cli


def main():
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\n\n[!] Application interrupted by user. Exiting. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
