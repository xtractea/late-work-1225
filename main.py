"""Labor dispute, 7:42 AM, one employee affected."""

STRIKERS = ["my alarm", "my bus", "my left shoe"]


def excuse() -> str:
    who = ", ".join(STRIKERS[:-1]) + f", and {STRIKERS[-1]}"
    return (
        f"I'm late because {who} unionized at dawn, "
        "picketing for weekends while my coffee mediates negotiations."
    )


def validate(line: str) -> None:
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert "late" in line and "union" in line


if __name__ == "__main__":
    line = excuse()
    validate(line)
    print(line)
