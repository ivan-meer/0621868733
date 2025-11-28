# Contributing to MusicVerse

First off, thank you for considering contributing to MusicVerse! It's people like you that make this such a great project.

Following these guidelines helps to communicate that you respect the time of the developers managing and developing this open source project. In return, they should reciprocate that respect in addressing your issue or assessing patches and features.

## How to Contribute

There are many ways to contribute, from writing tutorials or blog posts, improving the documentation, submitting bug reports and feature requests or writing code which can be incorporated into MusicVerse itself.

### Getting Started

1.  Make sure you have a GitHub account.
2.  Fork the repository on GitHub.
3.  Clone your forked repository to your local machine.
4.  Create a new branch for your changes.

### Branching Model

We use a simplified GitFlow branching model:

*   `main`: This branch contains production-ready code. All development should be done in separate branches.
*   `develop`: This is the main development branch. It's the base for all new feature branches and the target for all pull requests.
*   `feat/<feature-name>`: For new features. Branched from `develop`.
*   `fix/<bug-name>`: For bug fixes. Branched from `develop`.
*   `hotfix/<fix-name>`: For critical production bugs. Branched from `main`.

**Branch Naming Convention:**
Use a descriptive name for your branch, prefixed with the type of change (e.g., `feat/add-new-suno-model`, `fix/audio-playback-on-ios`).

### Commit Message Format

We follow the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification. This allows for automated changelog generation and helps keep the commit history clean and readable.

**Format:**
```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

**Example:**
```
feat: add support for extending tracks

Adds the new API endpoint and frontend components required for the "Extend Audio" feature. This includes the waveform visualization for selecting the extension point.

Closes #42
```

### Coding Style

*   **Python:** We use [Black](https://github.com/psf/black) for code formatting and [Flake8](https://flake8.pycqa.org/en/latest/) for linting. All code must be formatted with Black before submission.
*   **TypeScript/React:** We use [Prettier](https://prettier.io/) for code formatting and [ESLint](https://eslint.org/) for linting.
*   Configuration files for these tools will be included in the repository. Please ensure you have the appropriate extensions installed in your IDE.

### Testing

*   All new features must be accompanied by unit tests.
*   All bug fixes must include a regression test to prevent the issue from recurring.
*   Run the full test suite locally before submitting a pull request to ensure that your changes do not break existing functionality.

### Specification-Driven Development (SDD)

For all new features and significant changes, we follow a **Specification-Driven Development (SDD)** process. Before writing any code, you must first write a specification that is reviewed and approved by the Technical Steering Committee (TSC).

**Please read the full [Development Process documentation](docs/DEVELOPMENT_PROCESS.md) before starting work on a new feature.**

### Pull Request Process

1.  Ensure that your changes adhere to the approved specification (if applicable).
2.  Ensure that your code lints and all tests pass.
3.  Push your changes to your forked repository.
4.  Open a pull request to the `develop` branch.
5.  Fill out the pull request template completely, linking to the specification issue.
6.  The pull request will be reviewed by the TSC.
7.  Once approved, your changes will be merged into the `develop` branch.

Thank you for your contribution!
