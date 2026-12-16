# zBitx website

This folder is the zBitx website, served by GitHub Pages at
**https://drexjj.github.io/zbitx/**.

| Path | What it is |
|---|---|
| `index.html` | The home page: features, connections, downloads, install, update, help |
| `assets/` | Stylesheet, waterfall background, icons and photos for the home page |
| `manual/` | The operating manual, **generated**: don't edit these HTML files by hand |
| `manual-src/` | The manual's pages in Markdown (moved here from the GitHub wiki), plus their images |
| `build_manual.py` | Turns `manual-src/` into `manual/` with the contents menu and search |

## Turning it on (once)

In the repository on GitHub: **Settings → Pages → Build and deployment →
Source: Deploy from a branch**, branch **main**, folder **/docs**, then **Save**.
The site appears at https://drexjj.github.io/zbitx/ a minute or two later.

## Editing the manual

1. Edit or add a page in `manual-src/` (same Markdown as the wiki: `[text](Page-Name)`
   links to another page, `![alt](image.png)` for an image in the same folder,
   and `> [!NOTE]` / `> [!WARNING]` / `> [!CAUTION]` call-outs work).
2. A new page goes in the contents menu by adding it to `manual-src/_Sidebar.md`.
3. Rebuild and commit:

   ```console
   pip install markdown
   python3 docs/build_manual.py
   git add docs && git commit -m "Update manual"
   ```

The build prints a `check:` line for any link to a page or #section that doesn't exist.
`Home.md` becomes `manual/index.html`.

## The home page

`index.html` is plain HTML. The latest version, the SD card image button and the
front‑panel firmware button fill themselves in from GitHub when the page loads
(the top entry of `release_notes.md`, the newest release with an `.img.xz`, and
the newest `.uf2` in zbitxfrontpanel's `build` folder), so a new release needs no
change here.
