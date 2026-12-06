#!/usr/bin/env bash
set -euo pipefail

report="${REPORT_PATH:-static-analysis-report.md}"
printf '# Результаты проверок\n\n' > "$report"

run_check() {
    local title="$1"
    shift

    {
        printf '## %s\n\nКоманда: `' "$title"
        printf '%q ' "$@"
        printf '`\n\n```text\n'
    } | tee -a "$report"

    "$@" 2>&1 | tee -a "$report"
    printf '\n```\n\nКод завершения: 0\n\n' | tee -a "$report"
}

run_check '1. Black' black --check --diff src tests \
    vulture_whitelist.py vulture_tests_whitelist.py
run_check '2. Flake8' flake8 src --extend-ignore=CCR001
run_check '3. Когнитивная сложность' flake8 src \
    --select=CCR001 --max-cognitive-complexity=7
run_check '4. Pyrefly' pyrefly check --python-interpreter-path "$(command -v python)"
run_check '5. Vulture: исходный код' vulture src vulture_whitelist.py
run_check '6. Bandit: исходный код' bandit -r src
run_check 'Дополнительно: Vulture для тестов' vulture tests vulture_tests_whitelist.py
run_check 'Дополнительно: Bandit для тестов' bandit -r tests -b bandit-tests-baseline.json
run_check 'Pytest' pytest -q -p no:cacheprovider

if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
    cat "$report" >> "$GITHUB_STEP_SUMMARY"
fi
