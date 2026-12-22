#!/bin/bash
# Run macros in this repository.
# Usage: tests/run.sh /path/to/layout
# C++ macros: --check-macro, then execute, unless marked manual.
# Python: --python-inprocess and --python-external, unless marked manual.
set -u

if [ "${1:-}" = "" ]; then
    echo "usage: $0 /path/to/layout" >&2
    exit 1
fi

LAYOUT="$1"
if [ ! -x "$LAYOUT" ]; then
    echo "ERROR: layout executable not found: $LAYOUT" >&2
    exit 1
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
pass=0
fail=0
manual=0
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

is_manual() {
    case "$1" in
        geometry/zone-plate.layout) return 0 ;;
        geometry/circumference.layout) return 0 ;;
        geometry/round-cell-array.layout) return 0 ;;
        editing/replace-circles-made-of-path.layout) return 0 ;;
        editing/select-path-width.layout) return 0 ;;
        editing/extract-multi-layers.layout) return 0 ;;
        analysis/hierarchy.layout) return 0 ;;
        analysis/label-polygon-vertices.layout) return 0 ;;
        analysis/inductance-extraction.layout) return 0 ;;
        analysis/external-drc.layout) return 0 ;;
        files/tile-layout.layout) return 0 ;;
        files/thumbnail.layout) return 0 ;;
        files/def-to-oas.layout) return 0 ;;
        files/raith-gds-extension.layout) return 0 ;;
    esac
    return 1
}

run_one() {
    local label="$1"
    shift
    printf 'Running %s ...\n' "$label"
    if "$@" >"$tmp" 2>&1; then
        pass=$((pass + 1))
        printf '  ok\n'
    else
        fail=$((fail + 1))
        printf '  FAIL %s\n' "$label"
        cat "$tmp"
    fi
}

while IFS= read -r path; do
    name="${path#"$ROOT"/}"
    if [ "$name" = "parametric-shapes/shapes/shapelib.layout" ]; then
        printf 'Skipping %s (no main)\n' "$name"
        continue
    fi
    run_one "$name --check-macro" "$LAYOUT" --check-macro "$path"
    if is_manual "$name"; then
        manual=$((manual + 1))
        printf 'Running %s ...\n  manual test, not started\n' "$name"
    else
        run_one "$name" "$LAYOUT" "$path"
    fi
done < <(find "$ROOT" -name '*.layout' | sort)

while IFS= read -r path; do
    name="${path#"$ROOT"/}"
    run_one "$name (in-process)" "$LAYOUT" --python-inprocess "$path"
    run_one "$name (external)" "$LAYOUT" --python-external "$path"
done < <(find "$ROOT" -name '*.py' | sort)

total=$((pass + fail))
printf '\nAutomatic checks: %d/%d passed, %d/%d failed, %d manual\n' "$pass" "$total" "$fail" "$total" "$manual"
if [ "$fail" -ne 0 ]; then
    exit 1
fi
exit 0
