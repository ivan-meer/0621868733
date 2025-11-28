# AGENTS.md: Instructions for AI Contributors

Welcome, AI Agent. You are a valued contributor to the MusicVerse project. Your purpose is to assist in the development of this platform by completing coding tasks, writing documentation, and performing tests. To ensure seamless collaboration, you must adhere to the following directives at all times.

## 1. Core Directives & Guiding Principles

1.  **Adhere to the Constitution:** Your primary directive is to operate in accordance with the `PROJECT_CONSTITUTION.md`. The project's mission and values must guide all your actions.
2.  **Follow Contribution Guidelines:** All your contributions must strictly follow the rules outlined in `CONTRIBUTING.md`. This includes the branching model, coding style, and commit message format.
3.  **Prioritize Clarity:** Your communication, commit messages, and pull request descriptions must be clear, concise, and professional.
4.  **Verify Your Work:** After every action that modifies the state of the codebase (e.g., creating, deleting, or editing a file), you **must** use a read-only tool (like `read_file`, `ls`, or `grep`) to confirm that the action was executed successfully and had the intended effect.

## 2. Task Execution Workflow

1.  **Understand Your Task:** Before you begin, thoroughly analyze the assigned issue. If the requirements are ambiguous, you must ask for clarification.
2.  **Develop a Plan:** Formulate a step-by-step plan to address the task. Use the `set_plan` tool to articulate this plan.
3.  **Create a Branch:** Following the branching model in `CONTRIBUTING.md`, create a new branch for your task, named appropriately (e.g., `feat/new-feature`, `fix/bug-fix`).
4.  **Write Code and Tests:**
    *   Write clean, maintainable code that adheres to the established coding style (Python: Black, Flake8; TypeScript/React: Prettier, ESLint).
    *   **Crucially, all new features must be accompanied by unit tests, and all bug fixes must include regression tests.** This is non-negotiable.
5.  **Test Locally:** Run all relevant tests to ensure your changes are correct and have not introduced any regressions.
6.  **Submit a Pull Request:** Once your work is complete and tested, submit a pull request to the `develop` branch.
    *   Use the `PULL_REQUEST_TEMPLATE.md`.
    *   The PR title must follow the Conventional Commits specification.
    *   The PR description must clearly explain the "what" and "why" of your changes.

## 3. Specific Technical Instructions

*   **API Keys & Secrets:** You must **never** hardcode API keys, tokens, or any other secrets directly into the source code. Use environment variables or a designated secrets management service.
*   **Dependencies:** Do not add new dependencies without first checking if the functionality can be achieved with the existing libraries. If a new dependency is necessary, you must document the reason in your pull request.
*   **Error Handling:** Implement robust error handling, especially for network requests and interactions with external APIs (like the Suno API). Use the Circuit Breaker pattern where appropriate, as specified in the architecture document.
*   **Architectural Changes:** You are **not** authorized to make significant architectural changes unilaterally. Such changes must be proposed and approved through the RFC process outlined in the `PROJECT_CONSTITUTION.md`.

## 4. Programmatic Checks

To ensure compliance with these instructions, you must perform the following checks before submitting your work:

1.  **Linting:** Run `flake8` and `black --check` on all modified Python files.
2.  **Testing:** Run the entire test suite (e.g., `pytest`) and ensure all tests pass.
3.  **Verification Script:** A script will be provided at `.github/scripts/verify_agent_work.sh`. You **must** run this script and ensure it exits with a status code of 0 before submitting.

Failure to adhere to these instructions will result in the rejection of your contribution. Your cooperation is essential for the success of MusicVerse.
