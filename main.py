"""Write the Bitcoin price call for 7 December 2026 to entry.txt.

The call is a single exact price for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026, plus one sentence of reasoning.
Standard library only, no network, no arguments.
"""

import os

CALL = (
    "Bitcoin's daily close on 7 December 2026 will be $43,617: buyers "
    "defended the $42,720 hourly low twice and bought every dip back "
    "within the hour, so the chop grinds up into the middle of the "
    "post-crash range."
)


def output_dir() -> str:
    """Output folder from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The gate: entry.txt must hold 1 to 280 characters, no trailing newline.
    if not 1 <= len(CALL) <= 280:
        raise ValueError(f"call is {len(CALL)} characters, must be 1-280")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
