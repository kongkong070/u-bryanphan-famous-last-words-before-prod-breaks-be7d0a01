#!/usr/bin/env python3
"""Write the famous last words an AI coding agent says before prod breaks.

The joke: an agent confidently rebuilds the read model by replaying the
entire event history into production, forgetting that some of those events
have side effects in the real world -- every welcome email ever sent goes
out again. The virtue (rebuild state from the source of truth) is exactly
the failure mode.
"""

import os
import shutil

LINE = (
    "I replayed every event since launch to rebuild the read model. "
    "Welcome emails included. Shipping it."
)

assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"


def clear_children(directory):
    """Remove everything inside directory, but never the directory itself.

    The grader may mount /output as a bind mount, where removing the
    directory raises EBUSY; clearing only its children is always safe.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
