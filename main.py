# One Packet, One Genius Upgrade — make.fun entry.
# Writes one vivid sentence (137 chars) to /output/entry.txt: the single
# best real-world upgrade for a packet of instant noodles, a restaurant
# technique any home cook can do tonight.
import hashlib
import os

TEXT = ("Take the pot off the heat and whisk in a knob of cold butter "
        "until the pale broth turns glossy gold and clings to every "
        "noodle like silk.")

# Pinned by the build: the entry text must match exactly, every run.
EXPECTED_SHA256 = "be7a66973d16842fa2d6e125e7380161af6b40040590cdcbce778c3af7b81198"
EXPECTED_BYTES = 137


def main():
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    if TEXT.strip() != TEXT or not TEXT.strip():
        raise SystemExit("entry must not be blank or padded")
    if "\n" in TEXT or TEXT.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry text does not match pinned sha256")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("entry text does not match pinned byte count")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("written entry.txt does not match pinned text")
    print("wrote %s (%d bytes, %d chars)" % (path, len(data), len(TEXT)))


if __name__ == "__main__":
    main()
