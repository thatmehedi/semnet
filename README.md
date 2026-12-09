# Semnet — Local Wi-Fi File & Video Sharing

A lightweight Python + Flask web app to browse folders, view photos, stream videos, and download files from your PC to your phone over the same Wi-Fi network. Everything stays 100% local.

## Features
- **Folder & Breadcrumb Navigation**: Browse folders and subfolders inside `shared/` with a `/shared/...` path bar.
- **Auto-Grouped Sections**: Automatically splits items into **Folders**, **Photos**, **Videos**, and **Files** (hiding empty sections).
- **Fast for Large Folders**: Shows 8 items per section with a **Show all** toggle, plus quick-jump section pills and live search.
- **In-Browser Video Streaming**: Stream videos with forward/backward seeking (`conditional=True`) and one-click download.
- **Dark & Light Mode**: Theme toggle saved in the browser, responsive on both PC and mobile.

## How to Run
1. Install Flask:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the server:
   ```bash
   python app.py
   ```
3. Put files or folders inside the `shared/` folder.
4. Open on your PC at `http://localhost:8000` or on your phone using your PC's local IP (for example `http://192.168.x.x:8000`).

## Future Goals
- **Phone-to-PC Upload**: Upload photos, videos, and files from your phone directly into `shared/`.
- **QR Code Connect**: Show a QR code when the server starts so your phone can scan and open it right away.
- **Download Folder as ZIP**: One-click download for an entire folder.
- **Optional PIN Lock**: Simple password protection when using shared Wi-Fi.

