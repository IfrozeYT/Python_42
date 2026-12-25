import sys
import os


def main() -> None:
    """Explore command-line arguments using sys.argv."""
    print("=== Command Quest ===")
    print(f"Program name: {os.path.basename(sys.argv[0])}")

    arguments = sys.argv[1:]
    if not arguments:
        print("No arguments provided!")
    else:
        for index, argument in enumerate(arguments, start=1):
            print(f"Argument {index}: {argument}")

    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
