# Python `os` Module Exercise: The Directory Architect

## Overview
The `os` module is one of Python’s most essential tools for interacting with the operating system. It allows you to manage files, directories, and environment variables regardless of whether you are on Windows, macOS, or Linux.

This exercise covers the core `os` module and the essential `os.path` submodule.

---

## Goal
Create a script that builds a specific folder structure, populates it with files, renames them, and then cleans up—all while reporting metadata.

---

## 🏗️ The Exercise: "File System Scavenger Hunt"

### Phase 1: Setup and Navigation
1.  **Check current location:** Print your current working directory.
2.  **Create a Workspace:** Create a new folder named `Python_OS_Lab`.
    * *Tip:* Use `os.path.exists()` to check if it already exists so your script doesn’t crash.
3.  **Move In:** Change your current working directory to the new `Python_OS_Lab` folder.

### Phase 2: File Manipulation
1.  **Bulk Creation:** Use a loop to create 5 empty text files named `data_1.txt`, `data_2.txt`, etc.
2.  **Submodule Challenge (`os.path`):** Loop through the files you just created and print their **absolute paths** and their **file sizes** (they should be 0 bytes).
3.  **Renaming:** Rename `data_5.txt` to `final_report.txt`.

### Phase 3: Exploration and Cleanup
1.  **List Content:** Use `os.listdir()` to print everything inside your workspace.
2.  **Destruction (Careful!):** Delete all the `.txt` files you created.
3.  **Teardown:** Move back to the parent directory and remove the `Python_OS_Lab` folder.

---

## 📚 Key Submodules and Functions to Use

| Function / Submodule | Purpose |
| :--- | :--- |
| `os.getcwd()` | **G**et **C**urrent **W**orking **D**irectory. |
| `os.mkdir()` | Create a single directory. |
| `os.chdir()` | **Ch**ange **Dir**ectory. |
| `os.listdir()` | Returns a list of all files/folders in a path. |
| `os.rename(src, dst)` | Changes a file or directory name. |
| `os.remove()` | Deletes a file. |
| `os.path.join()` | Intelligently joins folder and file names (handles `/` vs `\`). |
| `os.path.abspath()` | Returns the full path from the root. |

---

## 💡 Pro-Tip: The Modern Alternative
While `os` is the industry standard, Python 3.4+ introduced the `pathlib` module. It treats paths as **objects** rather than strings, which many developers find more intuitive.



> **Note:** If you are working on a script that needs to be very robust across different operating systems, always use `os.path.join('folder', 'file.txt')` instead of manual strings like `'folder/' + 'file.txt'`.
