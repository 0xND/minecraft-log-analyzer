import sys


def read_lines(path: str) -> list[str]:
    try:
        with open(path, encoding="utf-8") as file:
            return [line.strip() for line in file]

    except FileNotFoundError:
        raise SystemExit(f"错误：找不到文件 {path}")


def extract_messages(lines: list[str], level: str) -> list[str]:
    messages: list[str] = []
    prefix = f"[{level}]"

    for line in lines:
        if line.startswith(prefix):
            message = line.removeprefix(prefix).strip()
            messages.append(message)

    return messages


def count_messages(messages: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}

    for message in messages:
        if message in counts:
            counts[message] += 1
        else:
            counts[message] = 1

    return counts


def print_messages(title: str, messages: list[str]) -> None:
    print(f"{title}数量：{len(messages)}")

    for number, message in enumerate(messages, start=1):
        print(f"{number}. {message}")


def print_counts(title: str, counts: dict[str, int]) -> None:
    print(f"{title}出现频率：")

    for message, count in counts.items():
        print(f"{message}：{count}")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("用法：python3 analyzer.py <日志文件>")

    path = sys.argv[1]

    lines = read_lines(path)
    errors = extract_messages(lines, "ERROR")
    warnings = extract_messages(lines, "WARNING")
    error_counts = count_messages(errors)

    print(f"日志文件：{path}")
    print(f"总行数：{len(lines)}")
    print()

    print_messages("错误", errors)
    print()

    print_messages("警告", warnings)
    print()

    print_counts("错误", error_counts)


if __name__ == "__main__":
    main()