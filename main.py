"""Entry for make.fun's "Your Cat's Name and Why It's Called That: One Line".

The program writes ONE line (at most 280 characters) to
/output/entry.txt: a cat's name, and why it is called that.
The line is stitched from three fragments; entry.txt receives
one unbroken sentence, so the chairman's CV reads in one breath.
"""
import os

LINE = (
    "My cat is called Chairman Meow because he parks himself on my "
    "keyboard during every video call, stares into the camera like "
    "he owns the company, and has never once paid rent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
