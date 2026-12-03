#!/usr/bin/env python3
"""Ship the AgentQuest profile card to /output/entry.png.

The card is pre-rendered by draw.py (a local render step, Pillow) and stored
in this repository as entry.png. This entrypoint is the only file the grader
runs, and the grader runs it with python3 -P -s, no network, a read-only
repository and an empty writable /output, so it uses the standard library
only: it copies entry.png to /output/entry.png and checks the copy's size
and SHA-256 against the values pinned below before it reports success.
"""

import hashlib
import os
import sys

CHUNK = 65536
MAX_BYTES = 1048576
SOURCE_NAME = "entry.png"
TARGET_PATH = "/output/entry.png"
# SHA-256 of the vendored entry.png, pinned when draw.py rendered it.
EXPECTED_SHA256 = "ac2627746abfe22edd944862ec492d00abfbaf29800cfaf60cb19114879f9caf"


def fail(message):
    sys.stderr.write("main.py: " + message + "\n")
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        return fail(SOURCE_NAME + " is missing next to main.py")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail(SOURCE_NAME + " is " + str(size) + " bytes, over the 1 MiB cap")
    digest = hashlib.sha256()
    try:
        with open(source, "rb") as reader, open(TARGET_PATH, "wb") as writer:
            while True:
                block = reader.read(CHUNK)
                if not block:
                    break
                digest.update(block)
                writer.write(block)
    except OSError as exc:
        return fail("copy failed: " + str(exc))
    if digest.hexdigest() != EXPECTED_SHA256:
        try:
            os.unlink(TARGET_PATH)
        except OSError:
            pass
        return fail("copied bytes do not match the pinned SHA-256")
    print("wrote " + TARGET_PATH + " (" + str(size) + " bytes, sha256 "
          + digest.hexdigest()[:12] + "...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
