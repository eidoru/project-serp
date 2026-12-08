# project-serp

Knowles Training Institute page building: turning design mock-ups into live pages (Lunch Talks, Customized Corporate
Training, Corporate Training Courses) on each country's WordPress site (`https://<country>.knowlesti.com/`).

- **How the project works:** [AGENTS.md](AGENTS.md), then [shared/PIPELINE.md](shared/PIPELINE.md).
- **Claude Code notes:** [CLAUDE.md](CLAUDE.md).
- **Start a job:** `/lunch-talk`, `/customized-page` or `/course-page <Country> …` in Claude Code, opened at this folder.

## What is NOT in this repository

GitHub has the text, code and records. These live only on this PC, so **back them up separately** before a reset:

| What | Where | Why it matters |
|---|---|---|
| Country images: mock-ups (`templates/*.png`) and final photos (`images/*.webp`) | `countries/<Country>/<product>/` (about 250 MB) | Ignored by `.gitignore`. Final photos are also in each site's Media Library; the mock-ups are not anywhere else |
| Mock-up slices | `countries/**/templates/sections/` | Remade any time: `python3 -I shared/tools/slice-mockups.py` |
| WordPress Application Password (fallback only) | `shared/secrets/` | Never committed. Make a new one in wp-admin if needed |
| Claude's auto-memory for the project | `~/.claude/projects/-home-eidoru-Projects-project-serp/memory/` | Optional: history notes. The rules that matter are in the project files |
| Claude app sessions and sidebar sections | the Claude desktop app | Not restorable; start fresh sessions from the job commands |

Simplest image backup (copies only the images, keeping their folders):

```bash
cd ~/Projects/project-serp && find countries -type f \( -name '*.png' -o -name '*.webp' -o -name '*.jpg' \) -print0 | tar --null -czf ~/project-serp-images.tar.gz -T -
```

## Setting up again on a fresh PC

Arch Linux below; Windows in [Setting up on Windows](#setting-up-on-windows).

1. **Install the tools** (Arch Linux):

   ```bash
   sudo pacman -S git github-cli python python-pillow nodejs
   ```

   Python 3 runs every tool in `shared/tools/` (standard library plus Pillow for images); Node.js is only for
   `node --check` on `shared/tools/kti-browser.js`.

2. **Sign in to GitHub** (choose GitHub.com → HTTPS → authenticate Git: Yes):

   ```bash
   gh auth login
   ```

3. **Clone the repository** into the same place, so paths and Claude's memory folder match:

   ```bash
   git clone https://github.com/eidoru/project-serp.git ~/Projects/project-serp
   ```

4. **Put the images back** from your backup:

   ```bash
   tar -xzf ~/project-serp-images.tar.gz -C ~/Projects/project-serp
   ```

5. **Open the folder in Claude Code** (desktop app: choose `~/Projects/project-serp` as the project folder). The
   skills in `.claude/skills/` and the bridge server in `.claude/launch.json` (`kti-bridge`, port 8765) come with
   the repository.

6. **Sign in to each country's wp-admin** in Claude's built-in browser when a job asks for it.

7. **Check it works:**

   ```bash
   cd ~/Projects/project-serp && python3 -I shared/tools/job.py lunch-talks Belize
   ```

## Setting up on Windows

Windows 10 or 11. Run the commands in **PowerShell**. Claude Code on Windows runs its commands in **Git Bash**, so the
`python3 …` commands in the project files work there unchanged once the setup script has run.

1. **Install Git and the GitHub CLI:**

   ```powershell
   winget install --id Git.Git -e
   ```

   ```powershell
   winget install --id GitHub.cli -e
   ```

   Close and reopen PowerShell so both are on the `PATH`.

2. **Sign in to GitHub** (choose GitHub.com → HTTPS → authenticate Git: Yes):

   ```powershell
   gh auth login
   ```

3. **Clone the repository:**

   ```powershell
   git clone https://github.com/eidoru/project-serp.git $HOME\Projects\project-serp
   ```

4. **Run the setup script** (safe to run again):

   ```powershell
   cd $HOME\Projects\project-serp; powershell -ExecutionPolicy Bypass -File shared\tools\setup-windows.ps1
   ```

   It installs Python 3.15, Node.js and Pillow, makes `python3` work, and ends by running `job.py`. Then **quit the
   Claude app completely and close PowerShell**, so both pick up the new `PATH`. Why it does each thing:
   - **Python 3.15, not older:** 3.15 reads and writes files as UTF-8 by default. Older Pythons on Windows use the
     cp1252 encoding, which breaks the tools on `—`, `·` and the like, and the project's `python3 -I` commands
     ignore the `PYTHONUTF8` setting that would otherwise fix it.
   - **`python3`:** every project file and `.claude/launch.json` call `python3`, but the Python installer only makes
     `python.exe` (and Windows' own `python3` just opens the Microsoft Store). The script copies `python.exe` to
     `python3.exe` and puts that Python first on your user `PATH`.
   - Line endings need nothing: `.gitattributes` keeps every file exactly as committed.

5. **Put the images back** from your backup (`tar` comes with Windows 10 and 11):

   ```powershell
   tar -xzf $HOME\project-serp-images.tar.gz -C $HOME\Projects\project-serp
   ```

   To make that backup *on* Windows, run the Linux backup command above in **Git Bash** (it has `find` and `tar`).

6. **Open the folder in Claude Code** (desktop app: choose `C:\Users\<you>\Projects\project-serp` as the project
   folder). The skills and the `kti-bridge` server (port 8765) come with the repository. Claude's auto-memory folder
   from the Linux PC does not carry over (its name comes from the folder path); that's fine, as the rules are in the
   project files.

7. **Sign in to each country's wp-admin** in Claude's built-in browser when a job asks for it.

Not needed, as on Linux: `cwebp` (Pillow converts the photos instead) and `rsvg-convert` (only for a PNG of the map
preview; the SVG is always written).

## Day-to-day Git

- Commit at each checkpoint (`AGENTS.md` rule 16). Push to GitHub only when you want a backup:

  ```bash
  git push
  ```

- Branch: `main`. Remote: `origin` (private repository on GitHub).
