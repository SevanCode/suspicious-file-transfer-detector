#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
for script in person1/*.sh person1/tests/*.sh person4/*.sh; do
    bash -n "$script"
done
for script in person1/tests/test_*.sh; do
    bash "$script"
done
python3 -m unittest discover -v
