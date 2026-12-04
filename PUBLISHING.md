# Publishing This Project on GitHub Pages

Follow these steps to publish your Python web app online using GitHub Pages:

1. **Create a public repository**
   - Sign in to [GitHub](https://github.com) and click the **+** icon in the top-right corner, then select **New repository**.
   - Enter a repository name (for example, `warehouse-shipment-summary`).
   - Make sure **Public** is selected, then click **Create repository**.

2. **Upload the five files at the top level**
   - On your new repository page, click **uploading an existing file**.
   - Drag and drop all five files (`index.html`, `shipment_summary.py`, `orders.csv`, `README.md`, and `PUBLISHING.md`) directly into the upload area.
   - Make sure they are placed at the root (top level) of the repository and not inside any folder.
   - Scroll down and click **Commit changes**.

3. **Open Settings, then Pages**
   - Click the **Settings** tab near the top of your repository.
   - In the left sidebar, scroll down to the **Code and automation** section and click **Pages**.

4. **Configure the branch and folder**
   - Under **Build and deployment**, set **Source** to **Deploy from a branch**.
   - Under **Branch**, select **main** from the first dropdown and **/ (root)** from the second dropdown.
   - Click **Save**.

5. **Open your live link**
   - Wait 1 to 2 minutes for GitHub to build your site, then refresh the **Pages** settings page.
   - A banner will appear at the top saying **Your site is live at...** with a link. Click it to open your app.

---

## Troubleshooting

### A file is missing or shows a 404 error
- Check your repository's main file list to confirm all five files are at the top level and not inside a subfolder.
- Check the exact spelling and lowercase/uppercase letters of `index.html`, `shipment_summary.py`, and `orders.csv`. GitHub Pages is case-sensitive.

### Changes do not appear yet after editing a file
- GitHub Pages usually takes 1 to 3 minutes to rebuild after you commit a change. Wait a moment and refresh the page.
- Your browser may be showing an older cached version. Do a hard refresh (`Ctrl + Shift + R` on Windows/Linux or `Cmd + Shift + R` on Mac) or open the link in a private/incognito window.
