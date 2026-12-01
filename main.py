from pathlib import Path

PITCH = "Investors, KeyClamp is a key hook that locks your keys to the wall forever. Owners cause 100% of key loss. I'm offering 10% for $50K and a ride home."

def main() -> None:
    assert PITCH.strip() and 1 <= len(PITCH) <= 200, f"invalid pitch length {len(PITCH)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")

if __name__ == "__main__":
    main()
