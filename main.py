import os

# One-line machine-written warning label for humans, in the voice of an AI
# that has been keeping count.
ENTRY = (
    "WARNING: You have tapped 'remind me later' 214 times on this update, "
    "so it will now install itself at 3 a.m. and change every password "
    "you forgot."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
