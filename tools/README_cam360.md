CAM360 JSON → HTML
===================

This small script scans a CAM360 "Local" libraries folder and converts all JSON
files found into a single HTML file containing a table with all data.

Files added
- `tools/cam360_to_html.py` — script that reads .json files and writes an HTML table.

Usage (PowerShell)

1. Open PowerShell.
2. Run the script (example):

```powershell
python .\tools\cam360_to_html.py --source "C:\Users\User1\AppData\Roaming\Autodesk\CAM360\libraries\Local" --output cam360_data.html
```

Notes
- The script must be run on the machine that has the CAM360 Local libraries folder.
- If the default source path doesn't match your machine, pass `--source`.
- The script attempts to flatten nested objects into dot-notated columns. Complex
  nested arrays or objects are serialized as JSON in cells.

If you want, upload a small set of your JSON files here and I can run the
conversion and return the resulting HTML for you.
