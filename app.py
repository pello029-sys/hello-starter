import argparse

STYLES = {
    "default": "Hello, {name}!",
    "formal": "Good day, {name}. How do you do?",
    "casual": "Hey {name}, what's up?",
    "excited": "OMG {name}!!! SO GREAT TO SEE YOU!!!",
}


def greet(name: str = "World", style: str = "default") -> str:
    template = STYLES.get(style, STYLES["default"])
    return template.format(name=name)


def main() -> None:
    parser = argparse.ArgumentParser(description="A simple greeting CLI")
    parser.add_argument("--name", default="World", help="Name to greet")
    parser.add_argument(
        "--style",
        choices=list(STYLES.keys()),
        default="default",
        help="Greeting style",
    )
    args = parser.parse_args()
    print(greet(args.name, args.style))


if __name__ == "__main__":
    main()
