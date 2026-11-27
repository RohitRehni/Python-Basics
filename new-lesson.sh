#!/bin/bash

# ==============================================================================
# Add a Python lesson file
# ==============================================================================
# Usage:
#   ./new-lesson.sh [--multi] <stage> <concept> <lesson>
#   ./new-lesson.sh 01-basics operators bitwise_op
#   ./new-lesson.sh --multi 02-intermediate classes bank_account
#
# Creates <stage>/<concept>/<lesson>.py. With --multi the lesson is a folder
# instead: <lesson>/main.py plus a helper.py module it imports, for lessons
# split across files (classes, modules). Missing stage and concept folders
# are created too. Lesson code can be piped in on stdin; otherwise a starter
# template is used.
# ==============================================================================

set -euo pipefail

MULTI=0
if [ "${1:-}" = "--multi" ]; then
    MULTI=1
    shift
fi

if [ $# -ne 3 ]; then
    sed -n '6,9p' "$0" | sed 's/^# //'
    exit 1
fi

STAGE="$1"
CONCEPT="$2"
LESSON="${3%.py}"

cd "$(dirname "$0")"

if [[ ! $LESSON =~ ^[a-z][a-z0-9_]*$ ]]; then
    echo "Lesson name must be snake_case, e.g. bitwise_op" >&2
    exit 1
fi

if [ -e "$STAGE/$CONCEPT/$LESSON.py" ] || [ -e "$STAGE/$CONCEPT/$LESSON" ]; then
    echo "$STAGE/$CONCEPT/$LESSON already exists" >&2
    exit 1
fi
if [ "$MULTI" = 1 ]; then
    FILE="$STAGE/$CONCEPT/$LESSON/main.py"
else
    FILE="$STAGE/$CONCEPT/$LESSON.py"
fi

# --- Lesson body: stdin if given, else the starter template ---
BODY=""
[ -t 0 ] || BODY="$(cat)"
if [ -z "$BODY" ] && [ "$MULTI" = 1 ]; then
    BODY="$(cat <<EOF
"""
Topic: $LESSON | Concept: $CONCEPT | Stage: $STAGE
Run:   python3 $FILE

Multi-file lesson: Python puts this file's folder on sys.path when you run it,
so the helper module next to it can be imported directly.

Explore:
* TODO: list what you want to try here
"""

from helper import greet


def main() -> None:
    print(greet("$LESSON"))
    # TODO: add your learning code here


if __name__ == "__main__":
    main()
EOF
)"
    mkdir -p "$STAGE/$CONCEPT/$LESSON"
    cat > "$STAGE/$CONCEPT/$LESSON/helper.py" <<'EOF'
"""A module of the lesson, imported by main.py."""


def greet(name: str) -> str:
    return f"Hello from the helper module of {name}!"
EOF
fi
if [ -z "$BODY" ]; then
    BODY="$(cat <<EOF
"""
Topic: $LESSON | Concept: $CONCEPT | Stage: $STAGE
Run:   python3 $FILE

Explore:
* TODO: list what you want to try here
"""


def main() -> None:
    print("Hello from $LESSON in $STAGE/$CONCEPT!")
    # TODO: add your learning code here


if __name__ == "__main__":
    main()
EOF
)"
fi

[ -d "$STAGE" ] || echo "Created stage $STAGE"
mkdir -p "$STAGE/$CONCEPT"
printf '%s\n' "$BODY" > "$FILE"

echo "Created $FILE"
echo "Run it: python3 $FILE"
