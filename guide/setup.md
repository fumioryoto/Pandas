# Windows setup and recovery

[Back to the start](../START_HERE.ipynb) · [Lesson roadmap](ROADMAP.ipynb)

This folder uses a local `.venv` with Python 3.14 and the packages in [requirements.txt](../requirements.txt). No activation is needed. In a fresh copy, the launcher uses `py -3.14` and needs internet once to install packages. Python 3.14 must already be available through the Windows Python launcher. After setup you can study offline. The optional documentation links require internet.

**VS Code** also works. Open the whole folder with the Python and Jupyter extensions installed. Open `START_HERE.ipynb` and choose **Select Kernel → Python Environments → .venv\Scripts\python.exe**. Use the notebooks in their original folders so the file paths work.

**Manual setup** from PowerShell in the project folder, if you need to create a new environment or restore packages.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab --LabApp.default_url=/lab/tree/START_HERE.ipynb
```

| Symptom | What to try |
|---|---|
| Browser stays closed | Wait for the terminal to finish starting. Open the local link it prints, including its token. Keep that link private. |
| `python` opens the Microsoft Store | Use the launcher or `.\.venv\Scripts\python.exe` here. |
| `ModuleNotFoundError` | Choose the local kernel and restart it. For missing `lab_support`, open the lab at its root and keep notebooks inside lessons or solutions. |
| `NameError` or an old result | Run the setup and preceding cells again. An edited cell takes effect only after running it. |
| `KeyError` | Inspect `df.columns.tolist()` on your own table and check spaces, capitals and whether the label is on the index. |
| `FileNotFoundError` | Check `Path.cwd()` and [rebuild the data](../data/README.md) if necessary. The million-row file is generated automatically in lesson 16 if absent. |
| Permission error saving Excel | Close the workbook in Excel before rerunning the export. |
| Kernel restarts on large data | Shut down other kernels. Use fewer columns and smaller batches. Test the logic on the practice file before retrying. |
| A check gives a different shape | Check whether the task requested a scalar, Series or DataFrame. Inspect your filters, index and sort order. |

To test the entire course locally, run `.\.venv\Scripts\python.exe tools\verify.py` from PowerShell. It runs saved notebook code in fresh kernels and refreshes example exports. It leaves notebooks unchanged. Use it only on notebooks you trust. Exercise placeholders are allowed in practice notebooks. Every worked answer must pass.

## Everyday notebook controls

- **Shift + Enter** runs a cell and moves to the next one. **Ctrl + Enter** runs it and stays there.
- **Esc**, then **B** adds a blank code cell below the selected one.
- A cell showing only `…` has its code folded. Select the cell and run it as usual. Click the dots to see the code if you want.
- If you see **Your turn**, edit the answer above the check. Run the edited cell before running the check again.
- To keep your place, run the checks and press **Ctrl + S**. The roadmap looks at the saved check messages. It cannot see edits that you have not run or saved. After changing an answer, rerun its check.
- To reset a confusing session, choose **Kernel → Restart Kernel**, then run the examples from the top in order.
- Save before you close a lesson. In JupyterLab, use **File → Shut Down** when you finish studying. You can also press **Ctrl + C** in the launcher window and follow the prompt.

## Extra resources

Use the [quick reference](quick_reference.md) when you forget a command. [Review questions](review.md) give you new examples after each stage. The [data dictionary](../data/README.md) explains the synthetic datasets. The [outputs folder](../outputs) holds practice exports. Example exports are replaced when you rerun their cells, so give your own versions different names.

For help from an AI tutor, share a small fictional example and say “Please explain why this result surprised me and give one hint. Let me try before you show the answer.”
