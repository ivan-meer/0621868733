#!/bin/bash

# This script is a mandatory check for all AI agents, as per AGENTS.md.
# It ensures that code contributions meet the basic quality standards of the project.

set -e # Exit immediately if a command exits with a non-zero status.

echo "🚀 Starting AI Agent work verification..."

# --- Helper Functions ---
function run_python_checks() {
    local service_dir=$1
    echo "-----------------------------------------------------"
    echo "🔍 Running checks in: ${service_dir}"
    echo "-----------------------------------------------------"

    if [ ! -f "${service_dir}/pyproject.toml" ]; then
        echo "⚠️ Warning: No pyproject.toml found in ${service_dir}. Skipping."
        return
    fi

    cd ${service_dir}

    echo "📦 Installing dependencies..."
    # Ensure we have a virtual environment and dependencies installed
    if [ ! -d "venv" ]; then
        python3 -m venv venv
    fi
    source venv/bin/activate
    pip install "poetry==1.8.2" > /dev/null
    poetry install > /dev/null

    echo "💅 Checking formatting with Black..."
    poetry run black --check .

    echo "🔬 Linting with Flake8..."
    poetry run flake8 .

    # We can add tests here later, e.g.:
    # echo "🧪 Running tests with Pytest..."
    # poetry run pytest

    deactivate
    cd - > /dev/null # Go back to the root directory silently
    echo "✅ Checks passed for ${service_dir}"
}

# --- Main Execution ---
BASE_DIR=$(pwd)

# Find all Python services (directories with pyproject.toml under services/)
for service in services/*; do
    if [ -d "$service" ]; then
        run_python_checks $service
    fi
done

echo "🎉 All verification checks passed successfully!"
exit 0
