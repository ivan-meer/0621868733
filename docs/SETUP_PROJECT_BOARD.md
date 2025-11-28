# How to Set Up the MusicVerse Project Board

This guide provides step-by-step instructions for creating and configuring the GitHub Project board to visualize and manage our workflow, as defined in our development process.

## Step 1: Create a New Project

1.  Navigate to the main page of the repository on GitHub.
2.  Click on the **"Projects"** tab.
3.  Click the **"New project"** button.
4.  Select the **"Board"** template.
5.  Name the project **"MusicVerse Workflow"**.
6.  Click **"Create"**.

## Step 2: Configure the Board Columns

Our workflow uses a specific set of columns that represent the lifecycle of a task. By default, the board template comes with "Todo", "In Progress", and "Done". You will need to customize these.

1.  On your new project board, click the dropdown arrow next to the "Todo" column title.
2.  Select **"Edit column"**.
3.  Rename it to **"Backlog"**.
4.  Click **"Save"**.

Now, add the remaining columns:

1.  Click the **"+ Add column"** button to the right of the existing columns.
2.  Name the new column **"Specification"**.
3.  Repeat this process to create the following columns in this specific order:
    *   `Backlog`
    *   `Specification`
    *   `To Do`
    *   `In Progress`
    *   `Review`
    *   `Done`

## Step 3: Set Up Basic Automation (Optional but Recommended)

You can configure the board to automatically move issues when their status changes.

1.  In the "Review" column, click the three dots (`...`) menu and select **"Manage automation"**.
2.  In the "Pull requests" section, enable the following presets:
    *   **"Newly opened pull requests"** will be moved here.
    *   **"Pull requests merged"** will be moved to `Done`.
3.  In the "Done" column, click the three dots (`...`) menu and select **"Manage automation"**.
4.  In the "Issues" section, enable the preset:
    *   **"Issues closed"** will be moved here.

This basic setup will provide a clear, visual representation of our project's progress.

## Step 4: Enable Advanced Automation with GitHub Actions

We have a powerful, pre-configured GitHub Actions workflow that will automatically manage the project board. It will add new issues and pull requests to the board and update their status as they move through the development lifecycle.

To enable it, you only need to perform one simple step:

1.  **Find your Project Number:**
    *   Navigate to the **"Projects"** tab in the repository.
    *   Click on the **"MusicVerse Workflow"** project.
    *   Look at the URL in your browser. It will look like this: `https://github.com/users/YOUR_USERNAME/projects/1`. The number at the end is your **Project Number**.

2.  **Update the Workflow File:**
    *   Open the `.github/workflows/project-automation.yml` file.
    *   Find the line that says `PROJECT_NUMBER: 1`.
    *   Replace the `1` with your actual **Project Number**.
    *   Commit and push this change.

That's it! The workflow will now dynamically find all the necessary IDs and begin automating your project board. It will handle moving items to the `Backlog`, `Specification`, `Review`, and `Done` columns automatically.
