# Visual Studio Code Workflow for Every Lesson

## 1. Open the repository
1. Start Visual Studio Code.
2. Choose **File → Open Folder...**.
3. Select your locally cloned `MadiVerse_Global_HelathTech` folder.
4. In Explorer, check that you see `README.md`, `docs`, `curriculum`, `projects`, `src` and `tests`.
5. If it is not on your computer yet, clone the GitHub repository first. Do not create a separate unrelated folder with the same name.

## 2. Create folders and files
1. In the left Explorer panel, hover over the parent folder.
2. Click the **New Folder** icon, or right-click the parent and choose **New Folder**.
3. Enter the exact folder name from the lesson and press Enter.
4. To create a file, click **New File**, type its full name and extension, then press Enter.
5. Press **Ctrl+S** to save.

Example: create `curriculum/foundations/day-005-graphs/`, then create `practical.py` and `README.md` inside it.

## 3. Where lesson code goes
- Small lesson exercise: `curriculum/<domain>/day-NNN-topic/`
- Standalone beginner project: `projects/foundations/<project-name>/`
- QMI reusable modules: `src/madiverse/qmi/`
- QMI runnable application: `projects/qmi_scientific_ai/`
- Unit tests: `tests/unit/`
- Integration tests: `tests/integration/`
- Functional tests: `tests/functional/`
- Research notebook: `research/research_notebooks/`
- Paper notes: `research/research_papers/`
- Lesson progress: `curriculum/progress/`
- Architecture/policies: `docs/`
- Business plans: relevant folder under `business/`

**Do not guess a location. Every lesson will provide the exact path and filename.**

## 4. Run your Python practical
1. Save your code.
2. Open **Terminal → New Terminal** in VS Code.
3. Confirm the terminal is at the repository root.
4. Run the exact command given in the lesson, for example:
   `python curriculum/foundations/day-005-graphs/practical.py`
5. Copy the full output or error when submitting your work. Do not mark tests passed unless you actually ran them.

## 5. Git workflow
Use Source Control to inspect changed files and review the diff before committing. Work on the assigned topic branch. Do not push or merge unless explicitly authorized. Never commit `.env`, credentials, patient data or private datasets.

## 6. What every lesson will tell you
- Exact folder path to open/create.
- Exact filenames to create.
- Which code you must write yourself.
- Which test file and test cases will be used.
- Exact terminal commands.
- Expected behavior and acceptance criteria.
- What code, screenshots or error logs to send for review.
- Whether a commit is requested. Pushing requires separate permission.
