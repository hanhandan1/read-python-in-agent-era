from argparse import ArgumentParser
from agent import answer


def main():
    parser = ArgumentParser(description="查询公开馆规")
    parser.add_argument("question", nargs="?", default="周日还书")
    parser.add_argument("--budget", type=int, default=1)
    args = parser.parse_args()
    print(answer(args.question, args.budget))


if __name__ == "__main__":
    main()
