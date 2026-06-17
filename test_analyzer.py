from analyzer import extract_messages, count_messages


def test_extract_errors():
    lines = [
        "[INFO] Starting Minecraft",
        "[ERROR] Failed to load mod iris",
        "[WARNING] Mod sodium is outdated",
        "[ERROR] Java version is incompatible",
    ]

    result = extract_messages(lines, "ERROR")

    assert result == [
        "Failed to load mod iris",
        "Java version is incompatible",
    ]


def test_extract_warnings():
    lines = [
        "[INFO] Starting Minecraft",
        "[WARNING] Mod sodium is outdated",
        "[ERROR] Failed to load mod iris",
    ]

    result = extract_messages(lines, "WARNING")

    assert result == [
        "Mod sodium is outdated",
    ]


def test_count_messages():
    messages = [
        "Failed to load mod iris",
        "Java version is incompatible",
        "Failed to load mod iris",
    ]

    result = count_messages(messages)

    assert result == {
        "Failed to load mod iris": 2,
        "Java version is incompatible": 1,
    }