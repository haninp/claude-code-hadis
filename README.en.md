# claude-code-hadis

[Bahasa Indonesia](README.md) · **English**

Replace the loading text in [Claude Code](https://claude.com/claude-code) ("Thinking…", "Pondering…" and the like) with authentic hadiths from Sahih al-Bukhari and Sahih Muslim. Something good to read while the AI works.

```
✻ Every good deed is charity (Bukhari 6021)…
```

> **Disclaimer:** the hadiths only appear in Claude Code running in the **terminal** and in the **VS Code extension**. They do not appear in the Claude Desktop app.

The collection lives in [`hadis.json`](hadis.json) (the `en` field is the English text) and anyone can correct or add to it. See [CONTRIBUTING.md](CONTRIBUTING.md) (in Indonesian; issues and pull requests in English are welcome).

## Install

Pick one.

### Option 1: ask Claude Code to do it

Open Claude Code and paste:

```text
Clone https://github.com/haninp/claude-code-hadis into my home folder,
read its install.py first, run it with --lang en --dry-run, and if it looks safe install it with --lang en.
```

### Option 2: terminal

Requires `git` and Python 3.8+. No extra libraries.

**macOS / Linux**

```bash
git clone https://github.com/haninp/claude-code-hadis.git
cd claude-code-hadis
python3 install.py --lang en --dry-run   # preview
python3 install.py --lang en             # install
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/haninp/claude-code-hadis.git
cd claude-code-hadis
py install.py --lang en --dry-run
py install.py --lang en
```

Restart Claude Code and you're done. Without `--lang en`, the Indonesian version is installed.

### Option 3: manual, no script

1. Open the Claude Code settings file:
   - macOS / Linux: `~/.claude/settings.json`
   - Windows: `%USERPROFILE%\.claude\settings.json`
2. Add the `spinnerVerbs` key to the existing JSON object (keep your other settings):

   ```json
   {
     "spinnerVerbs": {
       "mode": "replace",
       "verbs": [
         "Do not get angry (Bukhari 6116)",
         "Every good deed is charity (Bukhari 6021)",
         "A person will be with those whom they love (Bukhari 6168)"
       ]
     }
   }
   ```

3. Save and restart Claude Code.

`"mode": "replace"` shows hadiths only. Use `"append"` to mix them with the built-in text.

## What `install.py` does

- Reads `hadis.json` and sets **only** the `spinnerVerbs` key in `settings.json`. Other settings are untouched. If you already have your own `spinnerVerbs`, it is replaced.
- Creates a `settings.json.backup-<time>` backup before writing.
- Stops without changing anything if your `settings.json` is not valid JSON.
- Does not access the internet.

The script's messages are in Indonesian.

## Update

```bash
git pull
python3 install.py --lang en
```

## Uninstall

```bash
python3 install.py --uninstall
```

Or delete the `spinnerVerbs` key from `settings.json`.

## About the content

This collection holds three kinds of short text from Sahih al-Bukhari and Sahih Muslim, and the phrasing tells them apart:

- **Sayings of the Prophet ﷺ** — written directly with no leading name; only short ones that can be shown in full.
- **Companions' reports about the Prophet ﷺ** — what he commanded, forbade or did, e.g. "The Prophet ﷺ forbade …". These are not his spoken words.
- **Sayings of the Companions** — start with the Companion's name, e.g. "Mu'adh ibn Jabal: …". These are not hadiths of the Prophet ﷺ.

The chain of narration and any surrounding story or dialogue are not shown, legal details do not fit on one line, and wording can differ slightly between narrations. The Indonesian and English translations have not been reviewed by a scholar and are not a basis for religious rulings. For the full narrations and their context, see [sunnah.com/bukhari](https://sunnah.com/bukhari) or [sunnah.com/muslim](https://sunnah.com/muslim) and ask people of knowledge. Found a mistake? [Report it here](https://github.com/haninp/claude-code-hadis/issues/new/choose).

## Quote treasury (`kutipan.json`)

This file is **not** used for the loading text. It holds 96 Indonesian quotes of the Prophet's words ﷺ taken from articles on [atsar.id](https://www.atsar.id), covering 89 hadith numbers (Bukhari 28, Muslim 61), kept as reference material.

Each entry: `teks` (the quote as it appears in the article), `sumber` (hadith number; Muslim uses the Abdul Baqi numbering as on sunnah.com), `url` (source article), `judul`, `tanggal` (`YYYY-MM`, parsed from the article URL).

- Companion narrations, article authors' comments, Quran excerpts and quotes not found in Bukhari or Muslim have been removed. Numbers were matched against the Arabic wording in [hadith-api](https://github.com/fawazahmed0/hadith-api); they have not been checked one by one on sunnah.com and may differ from the number the source article gives.
- **The wording is not scholar-reviewed** — it may be a fragment or a paraphrase, and narrations differ slightly. Not a fatwa reference.
- Filter applied: 25–160 characters, at least 5 words, no digits/`HR`/brackets/URLs, no Arabic script, ends with punctuation.
- `install.py` does not read this file; only `hadis.json` feeds the spinner.
- atsar.id declares `Content-Signal: search=yes, ai-train=no, use=reference`; quotes here are used as reference with URL attribution, never as training data.

## License

[MIT](LICENSE). Free to use, copy and modify.
