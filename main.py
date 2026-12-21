import os

ENTRY = (
    "2:07 AM and you open me for the 4th time, stare at the pickles like "
    "they owe you rent — I keep your milk cold, not your life together."
)


# Construction notes (fridge-grumbles):
# - Beat 1 is a witnessed micro-event: the door swinging open at exactly
#   2:07 AM, for the 4th time that night, in the dark.
# - Beat 2 is the inventory complaint: staring at the pickles as if they
#   owe rent, while the fridge does the actual cold-keeping work.
# - Beat 3 reframes the job: keeping milk cold is in the contract,
#   keeping a whole life together is not.
# - The em dash before the reframe is the pause a tired appliance
#   takes before saying the part it has rehearsed since midnight.
MAX_CHARS = 139


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert "\n" not in text, "entry must stay on one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
