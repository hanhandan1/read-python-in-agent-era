from argparse import ArgumentParser
from agent import answer


def main():
    parser = ArgumentParser(description="Search public library rules")
    parser.add_argument("question", nargs="?", default="Sunday return")
    parser.add_argument("--budget", type=int, default=1)
    args = parser.parse_args()
    print(answer(args.question, args.budget))


if __name__ == "__main__":
    main()
