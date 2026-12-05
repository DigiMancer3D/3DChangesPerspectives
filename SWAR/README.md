<div align="center">

# 📝 SWAR — Script Writer and Reader

### Write the script. Organize the research. Read the show. Build the story.

**Local-first script authoring · Rich markup · Linked Reader/Editor · Story Arcs · Research outlines**

![Release](https://img.shields.io/badge/SWAR-v0.7.1--rc1--r4-F59E0B) ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Qt](https://img.shields.io/badge/GUI-PySide6-41CD52?logo=qt&logoColor=white) ![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)

[Features](#what-you-can-do) · [Quick start](#quick-start) · [Writing](#writing-with-swar) · [Research](#research-links-outline-and-storage) · [Linked scrolling](#linked-scrolling-and-presentation) · [Story Arcs](#story-arcs) · [Testing](#testing)

</div>

---

## What is SWAR?

SWAR is a desktop writing and reading environment originally developed for **3D Changes Perspectives**. It brings together the structure of a show script, the convenience of plain-text editing, and the visual organization of a formatted reading document.

Write in SWAR Script Markup, ordinary Markdown, or plain text; preview the result while you work; and keep research links available for the next stage of production. The Story workspace also supports structured `.arcs` records for planning narrative sequences.

SWAR is designed for local authoring and presentation. The source documents remain editable UTF-8 text files, rather than requiring a proprietary binary document format. The parser and HTML renderer can also be used without launching the graphical interface.

## What you can do

| Workspace / feature | Capabilities |
| --- | --- |
| Reader | Formatted, local reading view with copyable links and masked private fields |
| Editor | Multi-tab text editing, line numbers, markup highlighting, snippets and emoji tools |
| Split | Side-by-side writing and formatted preview, with optional linked navigation |
| Story | Edit and preview structured Story Arc records |
| Presentation | Teleprompter controls, readable sections, presentation boxes and independent Reader text scaling |
| Research | Standalone source blocks, inline Markdown links, tables and multi-link research notes |
| Outline | Produce a plain-text inventory of public source links beneath the document header |
| Storage Filler | Add research sources to a reusable storage area without discarding existing notes |
| Local tools | Search, replace, optional local spelling assistance and configurable themes |
| Export | Generate standalone HTML for local review or a text outline for another workflow |

### Current release: v0.7.1-rc1-r4 — Link & Scroll Update

The r4 smart-data extension and Link & Scroll Update improve research-heavy scripts and long split-view documents:

- Inline Markdown destinations are recognized by both the Reader and Outline extraction, including links inside table cells and presentation boxes.
- An existing Storage box can be filled again when new research is added.
- Source-line anchors now follow individual table rows and lines within expanded content blocks.
- Linked scrolling recalculates its position map after document or layout changes and aligns the beginning and end of both panes.
- The original SWAR source notation, Story Arc workflow and privacy masking remain available.

The update does not turn SWAR into a full CommonMark renderer or a web browser.

## Quick start

### Requirements

- Python 3.10 or later (the source uses modern Python type annotations).
- PySide6 6.6 or later for the desktop interface.
- pytest 8 or later for the supplied regression suite.
- Linux is the primary documented desktop-launcher environment. Windows and macOS users can try the Python entry point directly; the Linux desktop-entry scripts do not apply there.

### Get the application

SWAR is maintained in the [3DChangesPerspectives repository](https://github.com/DigiMancer3D/3DChangesPerspectives), inside its `SWAR/` directory.

```bash
git clone https://github.com/DigiMancer3D/3DChangesPerspectives.git
cd 3DChangesPerspectives/SWAR
```

### Kubuntu / Ubuntu

The supplied Linux setup script creates a local virtual environment and installs the requirements. From the SWAR application directory:

```bash
bash install_kubuntu.sh
bash launch_standard.sh examples/example.script
```

For application-menu integration, use the supplied desktop-entry installer:

```bash
bash install_desktop_entries.sh
```

### Arch Linux, CachyOS and other Linux distributions

Ensure Python and the necessary desktop/Qt runtime libraries are available. On Arch-based systems, install Python and pip through the distribution package manager if needed.

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python swar.py --standard examples/example.script
```

Using the virtual environment's Python executable directly avoids shell-specific activation commands. If Qt cannot load a platform plugin, consult the distribution's Qt runtime documentation; do not reinstall SWAR just to change its windowing environment.

### Everyday launch commands

| Command (from `SWAR/`) | Result |
| --- | --- |
| `bash launch_standard.sh` | Normal authoring workspace |
| `bash launch_reader.sh` | Restricted Reader workspace |
| `bash launch_standard.sh examples/example.script` | Open an example for editing |
| `venv/bin/python swar.py --standard` | Direct launch of the standard GUI |
| `venv/bin/python swar.py --reader examples/example.script` | Direct launch of Reader-only mode |

On Windows, the virtual environment executable is normally `venv\Scripts\python.exe`.

## Using the workspace

| Mode | Purpose |
| --- | --- |
| Reader | Read a formatted document without needing the editor pane |
| Editor | Work directly with the underlying source text |
| Split | Edit and see the rendered result alongside it |
| Story | Work with story records and structured narrative previews |

Use the **Mode** selector to switch between available workspaces. In the separate Reader-only launch, editing tools are disabled. The normal workspace provides Open, tabs, Reload, Refresh, Save, Outline and Tools controls.

The **Save** menu supports saving to the current file, choosing a new filename, or saving in `.script`, `.md`, `.txt` and `.arcs` formats. Select the format appropriate to the document; renaming an ordinary script to `.arcs` does not automatically create valid Story Arc records.

### Themes and local tools

| Theme selector | Theme |
| --- | --- |
| NIGHT | Dark Mode |
| LIGHT | Light Mode |
| PAPER | Paper Mode |
| TERM | Terminal Mode |
| OCEAN | Blue Mode |

Use **Tools** for Find / Search, Find & Replace, Spell Check, Linked Scrolling, Teleprompter, Clean Start and Help. `Ctrl+F` opens search and `Ctrl+H` opens replacement. Clean Start controls whether the next launch begins with an empty tab rather than the usual starter tabs.

The **Sections**, **Sub-Sect**, **End-Sect**, **Source**, **Emoji**, **MD** and **Template** tools provide authoring snippets. Spelling assistance uses local resources; it is optional and does not require an online writing service.

## Writing with SWAR

SWAR supports its own show-script notation alongside common Markdown. Use only the markup needed for the content; ordinary text remains valid.

### Supported files

| Extension | Intended content |
| --- | --- |
| `.script` | Structured show scripts, speaker notes and research |
| `.md` | Markdown documents with supported SWAR extensions |
| `.txt` | Plain text and compatible markup |
| `.arcs` | Structured Story Arc records |

### A small script example

```text
3D Changes Perspectives:: Example Research Episode

>>>> RESEARCH <<<<

"Introduce the topic and explain why it matters."

>> Supporting information <<

- https://example.com/research
  "Notes about the original source."

>>!!
Check the original source before presenting the conclusion.
!! !! !!<<

--- DISCUSSION ---

## Questions for the audience

- What did we learn?
- What should we investigate next?
```

### Markup reference

| Syntax | Use |
| --- | --- |
| `>> data <<` | Supporting data |
| `>>> verbatim <<<` | Verbatim material or exact cue |
| `>>>> title <<<<` | Section title |
| `>>>>> descriptor <<<<<` | Descriptive heading |
| `>>>>>> explainer <<<<<<` | Explanatory passage |
| `>>>>>>> major <<<<<<<` | Major explanatory passage |
| `>>!!` ... `!! !! !!<<` | Important block |
| `--- SECTION ---` | Named divider |
| `- https://example.com` | Traditional source line |
| `#` through `######` | Markdown headings |
| `**bold**`, `*italic*`, `___underline___`, `~~strike~~` | Inline styling |
| `` `literal text` `` | Protected inline code |
| `- [ ]`, `- [x]`, `- [%50]` | Checklist and percentage-list items |
| `[label](https://example.com)` | Labeled, copyable public link |

Additional supported markup includes blockquotes, nested lists, tables, color profiles, presentation spacing, special arrow symbols and fenced boxes. Escape markup punctuation with a backslash when it must remain literal. Inside tables, use `\|` for a literal pipe.

### Presentation windows

A labeled fenced box can organize research or presenter instructions within a larger script:

````text
```presentation
[Research Desk]
**Key point:** Compare the two approaches.
[Primary reference](https://example.com/primary)
[Further reading](https://example.com/reading)
```
````

These boxes are rendered as structured content rather than requiring a separate external presentation application. The r4 update also discovers their public Markdown links for outline generation.

For more examples, open [the Script Markup Specification](docs/SCRIPT_MARKUP_SPEC.md), [Markdown Help](docs/help/MARKDOWN_HELP.md) or the [example scripts](examples/).

## Research links, outline and storage

SWAR supports research documents where a single perspective may rely on several sources, or a single table may compare several approaches. There is no need to rewrite every source as a standalone source block merely to include it in an outline.

### Link recognition

| Source pattern | Example |
| --- | --- |
| Traditional source | `- https://example.com/research` |
| Markdown inline link | `[Reference](https://example.com/research)` |
| Several links on one line | `[A](https://example.com/a) and [B](https://example.com/b)` |
| Angle-bracket autolink | `<https://example.com/research>` |
| Labeled link with title | `[Reference](https://example.com/research "Notes")` |
| Query string | `[Search](https://example.com/?q=research&sort=date)` |
| Balanced URL parentheses | `[Topic](https://example.com/Topic_(Research))` |
| Table or presentation box | Markdown links and supported standalone URL cells or lines |

The shared recognizer preserves source order and destination text, including supported query strings and balanced parentheses. It supports HTTP(S) and `www.` destinations. In the local Reader, clicking a public link copies its destination for use elsewhere, instead of navigating away from the script.

### Example: a research comparison table

```markdown
| Approach | References |
| --- | --- |
| Approach A | [Overview](https://example.com/a) |
| Approach B | [Guide](https://example.com/b) · [Details](https://example.com/details) |
```

The Reader displays the formatted table. Outline extraction collects all three reference destinations, in the order in which they occur.

### Export Outline

1. Open the document and make the necessary edits.
2. Click **Outline** on the toolbar.
3. SWAR writes a `.txt` outline containing the first header line and public source destinations, one per line. For Story Arc records, the existing arc-outline behavior is retained.
4. In the standard workspace, check the resulting Storage area and save the document if you want to retain the changes.

Output filenames are derived from the source filename; for example, `Episode_shownotes.script` becomes `Episode_outline.txt`.

The outline is a source inventory, not a bibliography generator or an online citation verifier. Repeated occurrences in the source can be retained in the outline. Private fields, local paths, inline code, escaped link syntax and storage blocks are excluded from source discovery under the supported parsing rules.

### Storage Filler

Storage is an editable area in the source document for collecting links and adding notes. The normal GUI Outline action can populate it at the end of the document. A simplified example is:

````text
```storage
- https://example.com/a

My research notes for this source.
```
````

| Action | Behavior |
| --- | --- |
| First Outline action without Storage | Generate a new storage footer |
| Add more sources and export again | Append missing links inside the existing closed Storage box |
| Export repeatedly with unchanged links | Do not add duplicate missing entries |
| Existing notes or source rails | Keep them intact |
| Remove a source from the main script | Existing stored notes and entries are not automatically deleted |
| Unclosed Storage fence | Leave it unchanged rather than inserting into ambiguous content |

Storage itself is not rediscovered as new research. The Storage update changes the current editor buffer; it is not saved to the source file until the author saves it. Restricted Reader-only mode and Story Arc / Story workflows do not receive a Storage footer. The CLI `--outline` operation exports the text inventory without editing the input document.

## Linked scrolling and presentation

A rendered table row, paragraph or presentation window can occupy much more space than its source text. Synchronizing only the overall scroll percentage can therefore cause the Reader and Editor to drift apart, particularly in long scripts with unequal content heights.

SWAR's linked navigation uses source positions and corresponding rendered anchors rather than treating both panes as identical documents.

```mermaid
flowchart LR
    A[Editor source line] --> B[Parsed block and row anchors]
    B --> C[Reader layout positions]
    C --> D[Linked navigation]
    D --> E[Shared scrollbar and Reader view]
```

### Use linked scrolling

1. Open a script and choose **Split** mode (or Story where applicable).
2. Enable **Tools → Linked Scrolling**.
3. Navigate using the linked wheel/key gestures or the shared scrollbar beneath the panes.
4. Use each pane's own scrollbar when a small independent adjustment is useful.

The latest update adds anchors to individual table data rows, presentation-box lines, Important-block lines and percentage-list entries. Layout changes, preview refreshes, splitter resizing and Reader font scaling invalidate the cached positions and rebuild them as needed.

At the start and end of the shared scrollbar, both panes are intended to reach their corresponding endpoints. Linked gestures remain editor-led. The goal is alignment of related content, not pixel-identical layouts: a long rendered table row may still extend beyond the matching editor line.

### Reader scaling and teleprompter

- Hold **Ctrl+Shift** while scrolling over the Reader to adjust the body text scale without changing the source text. Recognized top-header content retains its original typography.
- Enable **Tools → Teleprompter** to expose the presentation scrolling controls, including speed and pause options.
- Turn Linked Scrolling off for independent navigation, or use the separate pane scrollbars for fine adjustment.

The updated position-map calculations have been regression-tested; visual synchronization still needs confirmation on the installed Qt desktop environment. See [Testing](#testing) for a repeatable test procedure.

## Story Arcs

The `.arcs` format is a structured record format used for narrative planning and Story Mode. Each record carries seven fields:

| Field | Role |
| --- | --- |
| Name | Identify the arc |
| Estimated | Estimated record value |
| Zone Type | Zone classification |
| Start Message | Opening narrative text |
| Map Ref | Map reference |
| Arc Data | Structured narrative content |
| Confirm Message | Confirmation text |

The parser can split supported Arc Data into story elements such as dialogue, information, directives and options. Story Mode provides a corresponding visual preview, and the Save menu supports `.arcs` output.

Start with [example_story.arcs](examples/example_story.arcs), [Story Mode demo](examples/story_mode_demo.arcs) or the [Arc help](docs/help/ARCS_HELP.script). The parser reports warnings for malformed records; consult these examples rather than assuming every delimiter or narrative convention is interchangeable with ordinary Markdown.

## Command-line tools

Run these examples from the `SWAR/` application directory, using the installed Python environment (substitute `venv/bin/python` for `python3` where appropriate).

```bash
# Open the graphical workspace
python3 swar.py --standard examples/example.script
python3 swar.py --reader examples/example.script
python3 swar.py --standard examples/example_story.arcs

# Produce standalone local HTML
python3 swar.py --render-html preview.html examples/example.script

# Export a public-link outline beside the source file
python3 swar.py --outline examples/example.script

# Inspect recognized blocks and document statistics
python3 swar.py --parse-summary examples/example.script

# Choose a rendering theme for HTML export
python3 swar.py --theme "Paper Mode" --render-html preview.html examples/example.script

# Use a separate preferences file
python3 swar.py --udata custom.udata --standard examples/example.script

# List available CLI arguments
python3 swar.py --help
```

HTML export is a local, standalone formatted document. Review it before sharing it; it is not a privacy-audited publishing system or a replacement for Field Guide Forge.

## Configuration and privacy

### User preferences

`SWAR.udata` is the application's ABI-style text preferences file, not JSON. It stores settings such as theme colors, mode, window and editing preferences, snippets, counters and linked-navigation options. Keep your own customized copy when updating the application. The `--udata` option allows an alternate preferences file.

`current.emoji` supports a customizable emoji inventory. The application searches the active document folder and configured local locations for this file. See the [User Guide](docs/USER_GUIDE.md) for lookup order and the supported text/JSON emoji formats.

### Private data and public sources

SWAR masks recognized secret metadata and private link syntax in its formatted Reader. The smart-data extension also supports uppercase `KEY: value`-style fields in recognized header and `:SECTION:` private scopes. Outside those scopes, ordinary uppercase labels should not be assumed to be private.

> **Important:** Masking is a display feature, not encryption or deletion. The original values remain in the source file. Do not commit scripts, preferences, backups or exports containing credentials, private URLs or personal information without reviewing them first.

Public-outline filtering applies to supported syntax and recognized fields. It is not a general-purpose secret scanner. A private URL written as an ordinary public link can still be included. The Reader-only launcher prevents editing in that workspace; it is not an operating-system access-control boundary.

## Connected production workflow

SWAR can be used by itself or as an authoring component in the DigiMancer streamer-tool workflow. A script can remain the working research and narration document while a separate Field Guide Forge project is prepared for visual presentation.

```mermaid
flowchart TD
    A[SWAR Script Writer and Reader] --> B[Script and public-link outline]
    A --> C[Local Reader or HTML preview]
    B --> D[Field Guide Forge authoring]
    D --> E[Private Show HTML]
    E --> F[DMS Live Switcher]
    F --> G[Deck Card Widget]
    H[Streamer Board and Console] --> A
    H --> D
    G --> I[OBS output]
```

| Project | Role |
| --- | --- |
| [Field Guide Forge](https://github.com/DigiMancer3D/Field-Guide-Forge) | Turn compatible scripts and research into authored field guides and presentations |
| [Streamer Board & Console](https://github.com/DigiMancer3D/Streamer-Board-Console) | Launch and manage local studio applications |
| [DMS Live Switcher](https://github.com/DigiMancer3D/DMS-Live-Switcher) | Coordinate supported live studio cues |
| [Deck Card Widget](https://github.com/DigiMancer3D/Deck-Card-Widget) | Display prepared and live-injected card content and QR data |

These integrations are optional. SWAR does not directly send DMS cues or inject Deck Card data; those responsibilities belong to the connected presentation tools. Import and review the resulting field guide in FGF rather than assuming every SWAR layout has an exact visual counterpart.

## Updating an existing installation

Save documents, close SWAR and back up your local changes. Update the existing application source instead of replacing personal scripts, `SWAR.udata`, local dictionaries, emoji files or desktop registrations. If using Git, inspect the working tree before pulling changes.

The Link & Scroll Update changes the following source files inside the `swar/` package:

| Module | Responsibility |
| --- | --- |
| `gui_shell.py` | Desktop interface, live preview and linked-scroll integration |
| `parser.py` | Parse content and retain source-line offsets |
| `renderer_html.py` | Format blocks, links and rendered anchors |
| `swar_smart_extension.py` | Smart fields, storage filling and Reader text scaling |
| `markdown_links.py` | Shared inline-link recognition |
| `scroll_map.py` | Source-position interpolation and scroll mapping |

The last two modules are required dependencies of the updated source. Keep the six files together when manually updating a checkout. No new GUI framework or dependency installation is required specifically for this patch when the existing PySide6 environment already works.

## Project structure

```text
SWAR/
├── swar.py                       # CLI entry point
├── requirements.txt
├── install_kubuntu.sh
├── launch_standard.sh
├── launch_reader.sh
├── install_desktop_entries.sh
├── run_selftests.sh
├── swar/
│   ├── parser.py                # SwarParser, ScriptDoc, Block
│   ├── renderer_html.py         # HTML and Reader rendering
│   ├── gui_shell.py             # Main desktop workspace
│   ├── gui_reader.py            # Reader helpers
│   ├── arc_tools.py             # ArcRecord and Story Arc utilities
│   ├── outline.py               # Outline text and output naming
│   ├── markdown_links.py        # Shared link grammar
│   ├── scroll_map.py            # Linked-scroll mapping
│   ├── swar_smart_extension.py  # Smart data, Storage and scaling
│   ├── editor_tools.py          # Editing and authoring tools
│   ├── local_tools.py           # Local utilities
│   ├── emoji_tools.py           # Emoji inventory helpers
│   ├── save_ops.py              # Save operations
│   ├── themes.py                # Theme definitions
│   └── udata.py                 # Preferences
├── docs/                        # Setup, markup and help material
├── examples/                    # Public sample documents
├── tests/                       # Regression tests
├── tools/                       # Release and desktop checks
├── desktop/                     # Linux desktop-entry templates
└── README.md
```

## Testing

Run the supplied tests from the application root, using the same Python environment that launches SWAR:

```bash
bash run_selftests.sh
# Or run pytest directly
venv/bin/python -m pytest -q
```

For checkouts containing the Link & Scroll regression files:

```bash
venv/bin/python -m pytest -q tests/test_link_scroll_update.py tests/test_link_scroll_qt.py
```

The optional Qt test uses an offscreen desktop backend. On Linux, if needed:

```bash
env QT_QPA_PLATFORM=offscreen venv/bin/python -m pytest -q tests/test_link_scroll_qt.py
```

### Manual Link & Scroll test

If the updated example has been included in your checkout, open `examples/link_scroll_demo.script`. Enable Linked Scrolling in Split mode and compare the Editor and Reader while moving through the uneven table and presentation window. Test both ends of the shared scrollbar, change the split width and adjust Reader scaling. Export an outline, add one public Markdown link, export again, and verify that the Storage box gains only the missing source without losing existing notes.

In the update's development tests, six focused non-GUI tests passed, including a 240-row table, URL extraction, repeat Storage filling and scroll-map calculations. The earlier archive test suite had five pre-existing failures before and after the patch. The optional Qt test was skipped in that environment because PySide6 was unavailable; the GUI must be checked on a real installation. Some older exact-output fixtures may also require updating because source-anchor metadata intentionally changed.

For desktop launcher and release-package checks, see `tools/desktop_launcher_doctor.sh` and `tools/verify_release_package.sh`.

## Troubleshooting and limitations

| Symptom | What to check |
| --- | --- |
| Application cannot import `PySide6` | Install the dependencies into the Python environment used by the launcher |
| Import failure for `markdown_links` or `scroll_map` | Update all six linked source modules together |
| Outline misses a source | Check that the URL uses supported public source syntax and is outside private/code/Storage scopes |
| Outline exports but Storage does not change | Verify normal authoring mode, a closed Storage fence and whether links are already present |
| Reader and Editor drift | Enable Linked Scrolling, use the shared navigation control and refresh the preview; run the focused Qt test |
| Reader opens no web page when a link is clicked | Copy-oriented links are intentional in local Reader mode |
| `.arcs` preview reports warnings | Check the seven-field structure against the Arc examples |

SWAR implements a useful subset of Markdown plus its own markup, rather than claiming full CommonMark compatibility. Reference-style links, multiline Markdown link definitions, linked images and arbitrary bare URLs embedded in prose are not newly supported by the Link & Scroll patch. Inline labels and URL parentheses have bounded nesting support. There is no automatic online link validation. Complex render layouts can differ in height from their source text, so whole-viewport pixel alignment is not guaranteed.

## Documentation and contributions

- [Installation guide](docs/INSTALL.md)
- [User guide](docs/USER_GUIDE.md)
- [Script markup specification](docs/SCRIPT_MARKUP_SPEC.md)
- [Markdown help](docs/help/MARKDOWN_HELP.md)
- [Arc help](docs/help/ARCS_HELP.script)
- [Example documents](examples/)

Contributions and issue reports are welcome, particularly for parser coverage, accessibility, desktop compatibility, documentation and reproducible scroll-alignment fixtures. Include the SWAR version, operating system, Python/Qt version, steps to reproduce the issue and a sanitized example document. Report issues in the [parent repository](https://github.com/DigiMancer3D/3DChangesPerspectives/issues).

## License and project

SWAR is part of **3D Changes Perspectives**, maintained by [DigiMancer3D](https://github.com/DigiMancer3D). See the [parent repository](https://github.com/DigiMancer3D/3DChangesPerspectives) for applicable licensing and project information.

---

**Write locally. Keep your research organized. Present with confidence.**
