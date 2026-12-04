# Warehouse Shipment Summary

## What This Page Does
This project runs a Python script (`shipment_summary.py`) directly inside your web browser using Pyodide. It reads warehouse order records from `orders.csv`, calculates shipped revenue by warehouse, counts cancelled and pending orders, displays the summary on the page, and lets you download the generated `summary.txt` report.

## How to Open It
- **Online (GitHub Pages):** Open your published GitHub Pages website link in any web browser on a computer or phone.
- **On Your Computer:** Because browsers block `fetch()` requests from local `file://` URLs, start a simple local web server in the project folder:
  1. Open a terminal or command prompt in this folder.
  2. Run `python -m http.server 8000`
  3. Open `http://localhost:8000` in your browser.

## How to Change the Data in `orders.csv`
1. Open `orders.csv` in a plain text editor (such as Notepad, VS Code, or directly on GitHub by clicking the pencil icon).
2. Keep the first header line unchanged:
   `order_id,warehouse,item,quantity,unit_price,status`
3. Add, edit, or remove order rows below the header using valid status values (`Shipped`, `Pending`, or `Cancelled`).
4. Save the file and reload the webpage to run the updated summary.
