---
layout: post
hidden: true
title: Guide to contributing to RetroReversing
permalink: /contributing
breadcrumbs:
  - name: Home
    url: /
  - name: Contributing to RetroReversing
    url: /contributing
recommend: 
  - introduction
editlink: ../../CONTRIBUTING.md
---

Thank you for your interest in contributing to RetroReversing! This guide explains some of the formatting guidelines and features you can use to make the posts on the page more engaging.

# Site Principles
The following are the main principles of the site and can help decide not only how to write the posts but also if content is applicable to this site or would be better suited to a different wiki.

## Audience
<div class="emoji">👥</div>
The target audience for the site are technically literate readers who likely already know how to program with modern programming languages but may be beginners when it comes to reverse engineering or programming in older languages and environments such as DOS. Bear this in mind when writing posts and try to reference any sources to back up claims. 

---
## The Content
The content of the site focuses on the **development process** and **technology** of video games from the **1980s** until around **2010**, with reverse engineering as a core aspect of the site, being the cornerstone of **digital archaeology**.

### Types of content we want
<div class="emoji">✅</div>

We want content related specifically to the game development process, this can include programming, development environments, artist software and general information about working in a retro game development studio. 

This can include:
* **Delving deep into a specific game or game engine** - looking at the game files and decompiling the executable code
* **Development Software** - General articles about a piece of software and its use in retro game development - e.g. 3D Studio Max, Deluxe Paint, Software Development Kits
* **Development hardware** - e.g. console development kits, arcade hardware, cheat devices, and even how retail hardware works
* **Tutorials** - on reverse engineering or writing emulators
* **Research material related to the game industry** - e.g. content of game industry conferences, programming/software books, game industry magazines, or even just game magazines from the past that contain interviews with game developers

### Let categories incubate smaller topics
<div class="emoji">🌱</div>
When adding information on a topic that is useful but not yet large enough for its own page, add it to the most relevant existing category or hub page first.
This keeps related research discoverable while avoiding lots of thin pages.

Many category pages are curated "awesome lists": hubs of high-quality links with useful technical context woven through them. Make the page enjoyable to read like a magazine article, with clear explanations and interesting details between resources, while keeping its value as a reference. Explain why a link is useful rather than leaving a bare directory of links. An "Awesome list of ..." excerpt is welcome when it accurately describes the page; do not remove that wording merely to make the page sound more neutral.

Question headings can make console hubs easier to browse and give each section a clear purpose. Look at questions asked on related console pages for useful gaps, then answer the ones that have console-specific sources. Keep existing material under an appropriate question instead of repeating it in a new section. Where a developer interview describes one project, present it as an example rather than a platform-wide norm; technical questions should lead readers to original manuals, surviving code or similarly strong sources.

Once a section grows large enough to stand alone, split it into a dedicated page and leave a short summary plus an internal link from the original category page.
The category page should remain useful as a high-level guide, while the dedicated page can hold the deeper history, technical details, references, and examples.

### Types of content we don't want
<div class="emoji">❌</div>

We don't want to duplicate the content of other sites; we aim to contribute to them where possible. We specifically focus on the more technical aspects of retro game development - there may be a better home for certain content.

Although there are exceptions to these rules, the kind of content we aim to avoid on this site includes:
* Content about cut content in games - please contribute to the excellent [The Cutting Room Floor](https://tcrf.net/The_Cutting_Room_Floor) and then link where applicable instead

### Link to High-quality website articles rather than duplicate
<div class="emoji">🔗</div>
Please try to link out to other sites that have high-quality information on a particular topic rather than rewriting the same content here. Content on this site should either link together sources from multiple places on the web into a cohesive article or include content not available elsewhere online.

However, please provide at least a brief description of the page you are linking to and its content before the reference so readers understand the relevance. The page here should still form a cohesive narrative even without the reader following the external links. If an external page is critical, tell the user to read it before continuing.

When the prose is talking about a specific external site, article, tool page, archive, or other resource, link the name or descriptive phrase directly in the body text.
Footnotes are enough when the source is only being used to support a claim, date, or technical detail, but a reader should not have to check the references section just to reach a resource being discussed.

### Reference when possible
<div class="emoji">📚</div>
We want to avoid spreading misinformation as much as possible, which can be tricky when researching old software tools since there can be conflicting information. Please reference sources so readers can verify whether the information is correct. You may use Wikipedia as a source but only as a last resort if no other websites have the information.

---
# Formatting Guidelines
Posts are written in [GitHub Flavored Markdown](https://github.github.com/gfm/) but also support additional Jekyll includes that can be used for more advanced components.

## Writing Style Rules
<div class="emoji">🔤</div>

For the writing style, think of each article as a technical handbook with references, not a blog post. 

Some general rules are below:
* **Avoid over-explaining** - Introduce only the key concept first, then provide practical examples or lists.
* **Use short paragraphs** - Break up long text with additional elements such as images, subheadings, lists, code blocks, or other features.
* **Avoid giant sentences** - Keep use of commas and semicolons to a minimum. Focus on short, readable sentences. Add newlines after sentences to break them up.
* **Tone**: Technically detailed, slightly conversational, but not casual. Avoid corporate, sales, or overly enthusiastic tones. You may include mild enthusiasm or analogies when they aid understanding but always return to clear, factual language.
* **Non-linear order** - Never assume the reader will follow a linear order. Each section should be standalone so they can read only the parts they are interested in.
* **Present then explain** - Present terminology as factual first, then justify or contextualize ("What is it?" then "Why is it useful?").
* **Identify first** - Open a game or source article with a direct identifying sentence: developer (and former name if the files still use it), year, genre, and what the game is based on or which platforms it shipped for. Do not open with a scene, joke, or isolated source detail. Those belong in later sections, once the reader is oriented. Fun and visual material should follow the introduction, not replace it.
* **Encourage hands-on experimentation** - Suggest trying tools, running commands, or inspecting files.
* **Write for readers, not archive investigators** - Explain what a file, measurement, or source excerpt reveals about the game. Assume readers do not have the source archive. Avoid directions to report findings, verify claims, or follow file paths in ordinary article prose. Reserve step-by-step instructions for clearly marked tutorials and interactive exercises; keep important evidence and uncertainty in the narrative.
* **Use stable site wording** - Avoid wording that implies a recent site change, such as "we now have", "now has its own page", or "this now lives". Prefer stable phrases such as "For the full history, see:" or "A dedicated page covers this in more detail:".

### Character Rules
<div class="emoji">🔤</div>

When copying and pasting between programs, **ASCII/UTF** characters can sometimes change from source to destination. 

We try to maintain consistent characters here are the main rules:
* **Quotes** - Never use the slanted `“` instead use the standard `"` for quotes.
* **Dashes** - For dashes, always use `-` and never `—` (em dash).
* **Standards only** - Don't use characters that are not on standard keyboards. 

### Spelling
We have automated spell checking with cspell but sometimes debug symbols and other technical terms may need to be excluded, if there is a big block of them you can you the following:
```
<!-- cspell:disable -->
debug symbols that are not spelled correctly but we want to keep for accuracy
<!-- cspell:enable -->
```

## Table of Contents 
* Do not generate your own table of contents as tyhis will be done at runtime based on the H1/H2/H3 etc elements.
* But DO make sure to use the full range of headings from H1->H5

Post body headings H1-H6 can be clicked to collapse their content up to the next heading of the same or higher level.
The arrow button also supports Enter and Space, and table of contents links expand the target section automatically.
Sections start expanded and remain visible when printing.

---
## Markdown Rules
Our pages tend to be broken up into different sections based on headings, headings are used for the table of contents and can be treated as distinct sections.

Here are some of the markdown rules:
* **Don't bold headings** - In Markdown, never use `**` to make the text bold in H1–H5 headings, as CSS handles this.
* **Don't use emoji's in headings** - Don't use emojis in headings themselves
* **Don't use backticks in headings** - Keep headings plain text and move inline code formatting into the paragraph below instead
* **Use HR before major sections** - Add a Markdown HR (`---`) when starting a new major section, such as before an H1 or H2's that are not the first subheading under a H2, same for H3 etc.
* **Use HR when jumping back up the heading hierarchy** - If a section ends at a deeper heading level and the next heading jumps back up, add a Markdown HR (`---`) immediately before the higher-level heading. For example, if an H4 section is followed by a new H1, place `---` directly before the H1.
* **No line between HR and Heading** - the next line after a HR (`---`) should be the heading itself
* **No line between heading and first paragraph** - the next line after a heading should always be the first paragraph of the section
* **Short inline code** - If the code is short, wrap it with backticks (e.g. `eax, 0x00`).
* **Don't mix bold and inline code** - Avoid `**\`literal\`**` styling. Use backticks for literals (commands, file names, extensions) and bold for emphasis, but not both at the same time.
* **HR before H2/H3** - Have an HR before HR/H3 but only if its not the first sub heading under a heading


### List Rules
<div class="emoji">🔹</div>

Rules for lists:
* Lists can improve readability when used appropriately but should only be used when the context makes sense, don't overuse lists.
* **Never use numbered lists** - Just use `*` for all unordered lists.
* **Always have a sentence before the list** explaining the list, never just have a list after a heading. The sentence should normally end with a colon `:` and there should not be a blank line between the colon and the first list element

If using a list, we have a preferred format for lists where each list item has a short bold part followed by a dash (-) and more information:
```markdown
First we always have a short sentence introducing the list:
* **Item title in bold** - More information about the item
```

However, if the list is too long (e.g. more than 10 items), use a Markdown table instead. The site supports searching within Markdown tables, which is not useful for short lists but ideal for long ones.

### Table Rules
* **Always have a sentence before a table** - Tables should be introduced by a short sentence that explains what the reader is looking at, rather than appearing immediately after a heading with no context.
* **Avoid excessive spacing** - Keep table rows compact so the markdown stays easy to scan and edit.
* **Do not pad table rows with extra spaces** - Keep Markdown tables compact so they stay easy to scan and edit.
* **Do not wrap tables in pipe characters** - Rows should not start with `|` because Markdown handles that automatically.


### Glossary Rules
* **Add a glossary for acronym-heavy pages** - If a page uses many technical acronyms or specialist terms, add a short glossary near the top.
* **Link first mention per section** - For glossary terms, link the first meaningful mention in each section to the glossary definition; avoid linking every occurrence.
* **Use stable glossary anchors** - Add explicit HTML anchors for glossary entries (for example `<a id="glossary-cop"></a>`) so in-page links remain predictable.

Here is an example of a good glossary section (it should be near the top of the page):
```markdown
---
## Glossary of Key Terms
If you are new to low-level SNES development terms, this quick glossary should help:

* <a id="glossary-cop"></a>**COP** - A 65c816 software-interrupt instruction used here as the SFX-DOS service call gateway.
* <a id="glossary-irq"></a>**IRQ** - A normal hardware interrupt used for routine device events.
```

---
## Frontmatter Rules
The frontmatter at the top of each page should follow the current site pattern rather than copying older pages blindly.

Use this as the standard shape for new pages:
```yaml
---
layout: post
tags:
- gameboy
- leak
title: Example Page Title
category: gameboy
# category can also be a list when a page belongs to multiple areas:
# category:
# - gameboy
# - leak
image: /public/images/example.jpg
permalink: /example-page
breadcrumbs:
  - name: Home
    url: /
  - name: Example Section
    url: /example
  - name: Example Page Title
    url: #
recommend:
- gameboy
- leak
editlink: /path/to/file.md
updatedAt: '2026-03-29'
---
```

These are the main fields and what they are for:

Field | Purpose
---|---
`layout` | Usually `post` for normal RetroReversing pages
`tags` | Search/discovery tags for the page, and the values other pages match against in their `recommend` lists, only use valid tags from `valid-tags.json`
`title` | Full page title shown in the page header and metadata (do not use colons! as it messes with the yaml frontmatter)
`category` | Main site grouping such as the games console name or others such as `leak`, `introduction`, `gameengines`, `maths`, or another section-specific category. This can be a single value (`category: leak`) or a list (`category: [leak, snes]`) when a page belongs to multiple categories.
`image` | Optional preview image. Preserve an existing valid image; on new pages, leave it out when using the thumbnail generator. Setting it skips generation and makes cards use that file.
`placeholderimages` | Local repo image paths, usually box art, blended into the generated social and discovery thumbnail when no valid curated preview exists. The generator only runs when `image` and `twitterimage` are omitted. It draws up to two paths, side by side.
`twitterimage` | Absolute URL version of the preview image for social sharing. Preserve an existing valid URL; leave it blank on new pages when using the generator.
`permalink` | Final public path for the page (do not end with a trailing `/`; that is legacy format we are moving away from)
`breadcrumbs` | Breadcrumb trail shown at the top of the page
`recommend` | Related-topic tags used to build the recommended sidebar and card labels; these should usually be chosen from tags already used elsewhere on the site, only use valid tags from `valid-tags.json`
`editlink` | Repo-relative path used for the "Edit on GitHub" link
`updatedAt` | Last meaningful content update date for the page
`excerpt` | Optional short summary for pages that need it
`hidden` | Optional flag for pages that should not appear in normal discovery
`videocarousel` | Optional list used only on pages that embed the video header carousel (avoid using)

Some frontmatter keys are now legacy or optional:
* **Only add optional keys when they are actually needed** - Avoid copying large frontmatter blocks from unrelated pages
* **`tags` and `recommend` do different jobs** - `tags` are the canonical topic labels on a page, while `recommend` tells the site which tag groups to pull related content from
* **`recommend` now falls back to `tags` when it is missing** - If you omit `recommend`, the recommended sidebar and card label will use the page's `tags`
* **Only set `recommend` when you want something more specific** - In many cases `tags` are enough, but `recommend` is useful when a page should point readers toward a narrower set of related topics

When creating a new page, it is better to start from the modern minimal pattern above than to clone an old page with stale fields.

---
## Referencing Format
<div class="emoji">📚</div>
We use the footnote Markdown format for references, all references should be at the end of the page under a H1 References heading. Each reference is numbered and can be references in multiple places throughout the page using that number like so: `[^1]`. 

When a footnote appears at the end of a sentence, put the reference before the final period, like `text [^1].`, not `. [^1]`

If it's a link, ensure it's a valid Markdown link so it's clickable:

```markdown
---
# References
[^1]: [Reference Name](https://...)
[^2]: Page X of Book Y
```

### External links vs citations
Footnotes are for sources backing up claims (dates, attribution, technical assertions, quotes, etc). Not every link on a page needs to be a footnote, especially when the link is there as "further reading" that you want the reader to click.

If you include an external link inline as part of a sentence, keep it as a normal Markdown link and only add a footnote if the link is acting as evidence for a specific claim.

For an individually featured external resource, use the `link-to-other-site.html` include so it renders consistently and includes a short description.
Keep links in prose, lists, and tables as normal Markdown links, especially when grouping several resources:

```ruby
{% raw %}
{% include link-to-other-site.html
  title="Example external article title"
  url="https://example.com/article"
  description="1-2 sentences describing why this link is relevant." %}
{% endraw %}
```

---
### Link card spacing
Never place two `link-to-other-post.html` or `link-to-other-site.html` cards directly after each other.
This applies to any combination of the two includes, whether called with `include` or `include_cached`.

Separate link cards with meaningful article content, such as a paragraph explaining the next resource, a table, or a code example.
Blank lines, comments, headings, and horizontal rules alone do not count as separation.
Do not add filler text just to separate cards.

When several related resources belong together, use inline links in a cohesive paragraph, an introduced list, or a table instead of stacking cards.
For example, link to the SNES hardware guide in the section introduction and discuss the Yoshi's Island and A Link to the Past source pages together in prose, rather than displaying three consecutive cards.

---
### Linking to other RetroReversing pages
<div class="emoji">🔗</div>
You don't need footnotes to reference posts from RetroReversing.com.
For an individually featured page, use the handy include (the permalink must match the post exactly or it will not display).
For grouped resources, use normal inline links in prose, lists, or tables:

```ruby
{% raw %}
{% include_cached link-to-other-post.html post="/permalink-goes-here" %}
{% endraw %}
```

When mentioning a company or console that already has a dedicated category page, link the first meaningful mention in that section to the relevant RetroReversing page.
For example, use `[Datel](/companies/datel)`, `[Sony PlayStation](/ps1)`, or `[PlayStation 2](/ps2)` in normal prose.
Do not link headings just to satisfy this rule; keep headings plain and link the first suitable mention in the body text instead.

---
## Rules for Code Examples
For code that could be useful to run interactively in the browser, provide the example in TypeScript. Otherwise, use Python for any scripts intended to run locally.

Keep code examples in the standard Markdown format, using backticks with the language name to apply syntax highlighting.
For assembly language use `nasm` to get the correct syntax highlighting.

### Mermaid Diagrams
Mermaid can be useful for visualising build flows, folder relationships, or how source files connect together.

When using Mermaid:
* **Use it sparingly** - Only add a diagram when it makes the structure easier to understand than a paragraph or table would.
* **Bold the first line in each node** - If a node has a title and a second explanatory line, make the top line bold so the eye can separate the label from the explanation.
* **Keep labels short** - Treat Mermaid like a visual summary, not a paragraph block.

Example:
```mermaid
flowchart LR
  A["<b>MIFES</b><br>edit source modules"] --> B["<b>ISDMG</b><br>assemble sgb_main"]
  B --> C["<b>ISLINK</b><br>link sample image"]
```

### Interactive Code
Sandpack can be used to run react/typescript:
```html
<rr-sandpack
  template="react-ts"
  app="/public/js/sandpack/examples/SnesRomHeaderViewer.tsx">
</rr-sandpack>
```

### Binary Parser
See [../tools/n64RomViewer.html](../tools/n64RomViewer.html)
```
file-parse.html include
```

## Folder listings
When a section is listing folder contents, prefer the existing includes over raw HTML or plain bullet dumps:
* Use `connected-folder-tree.html` when showing folders with subfolders or a nested directory structure
  `folder` should be the short display name and `path` should be the longer location, for example `folder="trunk"` and `path="agb_bootrom/trunk"`

Example:
```markdown
## The FZERO Source code directory (/src/FZERO)
The FZERO folder si where the main source code live and it contains the following sub-directories:
{% capture fzero_root_body %}
The archive is split very neatly into the game itself and the DOS-side tools used to generate its content.
{% endcapture %}

{% capture folder_items %}
- Game - Assembly source code for the game
- Tools - C source code for the tools used to make the game
{% endcapture %}

{% include connected-folder-tree.html folder="FZERO" path="/src/FZERO" body=fzero_root_body version="/" content=folder_items %}
```

For a browsable archive with many files, use the reusable `archive-explorer.html` include. Its content lives in a JSON file under `public/data`; the component's `layout` selects a visual skin. `sgi` is available, and another era can be added as a CSS skin without changing the file data or browser behavior.

```liquid
{% include archive-explorer.html manifest="/public/data/example-archive.json" layout="sgi" title="Example Archive" layout_label="SGI desktop simulation" %}
```

The JSON uses `version`, `root`, `initialPath`, `locations`, `folders`, and `files`. 
Each file has a relative `path`, byte `size`, short `description`, optional `basis` explaining whether the description was verified or inferred, and optional lowercase `md5` checksum of the complete file. 
Use `folderDescriptions` records with `path`, `description`, and optional `basis` to explain directories. An optional `note` appears below the browser. 
Publish names and metadata only when file contents cannot be hosted. Exclude `.DS_Store` and other incidental operating-system metadata. Inspect file headers, source declarations, or formats before assigning a purpose; when those do not establish one, say so. Omit copied or extraction timestamps when they do not preserve the original file dates.

### Interactive game data visuals
Use `game-data-visual.html` for a small interactive chart or source-system explanation. Pass a game-specific data object through `config` and a unique `id` for each instance. The include supports `bars`, `reveal`, `timeline`, `stages`, `pipeline`, `mode-table`, `card`, `meter`, `collection`, and `occlusion` variants. Its shared CSS and JavaScript contain no game-specific text or values. Load `/public/css/game-data-visual.css` and `/public/js/game-data-visual.js` once on the article.

For example, `_data/example_game_visuals.yml` can define a chart:

```yaml
sound_files:
  variant: bars
  eyebrow: Sound archive
  title: Sample formats
  controls_label: Chart view
  caption: Counts were measured from the surviving files.
  options:
    - key: format
      label: By format
      bars:
        - {label: AIFF, value: 120}
        - {label: VADPCM, value: 45}
```

Then place it in the article with `{% raw %}{% include game-data-visual.html id="example-sound-files" config=site.data.example_game_visuals.sound_files %}{% endraw %}`. The `variant`, `eyebrow`, `title`, and `caption` include parameters may override the same fields in `config`. See `_data/turok_game_visuals.yml` for complete examples of every variant. Keep source evidence and uncertainty in the surrounding article text and captions; diagrams are explanatory models unless they reproduce measured data.

Choose the variant for the relationship the reader needs to understand:

Variant | Best use | Configuration
--- | --- | ---
`bars` | Compare measured counts, sizes, or durations from an archive. | `options` with labeled `bars` containing numeric `value` fields.
`reveal` | Show how a gate, discovery flag, or other condition changes what is visible. | `cells` with `label`, optional `initially_visible`, `revealed_label`, or `gate`.
`timeline` | Step through a sequence of inputs or events. | Ordered `options` with `badge`, `heading`, `copy`, and optional `code`.
`stages` | Compare short state transitions for several mechanisms. | `options` with a `steps` list and explanatory `note`.
`pipeline` | Trace checks, data, or effects in order. | `options` with ordered `nodes` containing `step`, `heading`, and optional `code`. For sight or sound routes, an option may add `signal` (`sight` or `sound`), `signal_label`, and `signal_detail` to show a meaningful cue above the steps.
`mode-table` | Let readers inspect real rows from a game mode or state table. | `options` with `group`, `heading`, `copy`, `animation`, optional `setup`, `update`, `speed`, and `flags`. `field_labels` can rename the five displayed fields.
`card` | Compare short text, UI, or localization variants in one place. | `options` with `heading`, `copy`, and optional `branch`.
`meter` | Let readers move through a source-defined countdown or threshold. | `max_value`, `warning_start`, `unit`, and explanatory phase labels and copy.
`collection` | Show how individually collected pieces build a bitmask or set. | `slots` with distinct numeric `bit` values, plus collection and completion labels.
`occlusion` | Explain a weighted visibility test using clear or blocked samples. | `samples_count`, `focus_index`, `focus_weight`, and `options` with binary `samples` masks of that length.

Write the factual explanation beside the visual so the article still makes sense without interaction. State whether numbers were measured, text is excerpted, or a scene is schematic; never present fabricated steps or maps as recovered game data. Keep each option short enough to scan, and provide descriptive control labels and a caption. Use `article-figure.html` for a single historical image, `article-gallery.html` for image comparisons, or `archive-explorer.html` for a large file tree; the game data visual is for a focused relationship that benefits from switching or revealing states.

---
# Tips for making the pages more visually engaging and readable
<div class="emoji">💡</div>
The last thing we want is for our pages to be boring or a chore to read. We are writing about games so it should be fun and visual! This section lists components you can use to ensure posts are not giant walls of text.

## Structure for new game-specific pages
Start a new page about an individual game with a short introduction and its box art so readers can identify the title, platform, and edition.
Open with a direct identifying sentence: developer (and former name if the files still use it), year, genre, and what the game is based on or which platforms it shipped for.
Do not open with a scene, joke, or isolated source detail. Those belong in later sections, once the reader is oriented. Fun and visual material should follow the introduction, not replace it.
Then show the physical cartridge or other release medium, followed by a view inside it (such as the PCB) when a relevant image is available. Caption each image with what it shows and credit its source. Match images to the game and platform being discussed; do not present a different revision or a later game's hardware as evidence for this one.

After the physical overview, introduce the development hardware and software used to make the game. Include confirmed tools first and label deductions or tools known only from related games clearly. Then move into the source code, file layout, assets, build process, and technical analysis. This visual-to-technical progression is modeled on the [Turok 64 source code analysis](/turok64sourcecode). Keep sections useful on their own for readers who jump directly to the technical material.

If box art, physical media, internal photos, or tool evidence cannot be found, say so briefly where relevant and continue with the available material. Do not add speculative images or claims merely to fill the sequence. For digital-only games, use an appropriate release image or screenshot in place of physical media.

### Feed box art into the thumbnail generator
For new game, leak, and source pages without a curated preview image, list local WebP covers in `placeholderimages`. The generator blends up to two of those images into the social and discovery thumbnail. Before changing an existing page, check its `image` and `twitterimage`: preserve each valid image instead of replacing it with a generated placeholder.

The usual steps are:
* Check existing `image` and `twitterimage` URLs and keep them when they load correctly
* On a new page without a valid curated preview, omit `image` and `twitterimage` so the generator can run
* Store matching box art in the repo as WebP
* Prefer Libretro `Named_Boxarts` covers, converted to WebP, over hotlinked MobyGames or Fandom URLs
* List one or two local paths in `placeholderimages`, with the most relevant platform first
* Keep in-article figures for the covers readers should see in the body
* Run `node scripts/generate-placeholder-social-images.js` and commit `public/generated/placeholders/<permalink-slug>.jpg`

For a dual-platform source page the frontmatter looks like this:

```yaml
placeholderimages:
- /public/games/chicken-run/Chicken-Run-Dreamcast-USA.webp
- /public/games/chicken-run/Chicken-Run-PlayStation-USA.webp
```

Two listed images appear side by side on the card. A single image is centred. Category artwork from `_config.yml` fills unused slots only when fewer than two `placeholderimages` exist. If you set `image`, the generator is skipped and cards show that one file instead.
---
## Make substantial articles visual
For substantial history, development-tool, and archive articles, plan the illustrations alongside the prose rather than waiting for a separate request for images.
Aim for the rhythm of a well-illustrated technical magazine: readable sections punctuated by evidence the reader can actually see.
The [SEGA DTS article](/sega-dts) is an example of this approach.

Choose visuals that help explain the adjacent text:
* **Primary-source material** - Prefer original newsletter covers, manual diagrams, catalogue photographs, advertisements, tool interfaces, and staff photographs when available.
* **A purpose for each image** - Show the equipment being discussed, the interface a developer used, or the publication that carried an announcement. Avoid unrelated decoration or repeating the same image.
* **Varied layouts** - Pair related covers or screenshots, group hardware photographs for comparison, and give a detailed document or important photograph more space. Spread visuals through the article instead of collecting them all at the end.
* **Readable captions** - Explain what the reader is seeing and why it matters. Link the source, identify the issue/page or archive filename, and label crops or reconstructions accurately.

Inspect local source collections and existing site assets before searching elsewhere.
Render useful pages or regions from archival PDFs; do not use generated imagery to stand in for historical evidence.
Keep original low-resolution artwork recognisable rather than inventing missing detail.
Select enough images to support the subject without a fixed quota, and keep brief reference pages or small edits proportionate.

### Image layout and verification
Use descriptive filenames and alt text, and provide intrinsic width and height so loading images does not shift the article around.
Use WebP for new images added to the repository. Prefer lossless WebP for original pixel artwork, icons, and images that need transparency. Do not add new PNG or JPG files when WebP can represent the same image. Existing PNG, JPG, and GIF files can stay until they are replaced.
Offer a working full-size image link for scans and screenshots whose details are too small in the article.
Do not promise a lightbox unless it actually opens in the rendered page.

Use existing components where suitable, and scope any additional layout CSS to the article or a reusable component.
Use the site colour tokens for borders, surfaces, and caption text.
Paired or grouped images should stack on narrow screens, retain their aspect ratios, and have horizontal, readable captions.

Check the rendered page on desktop and a narrow viewport: confirm images load, captions remain legible, enlargement links work, and figures do not overflow or distort.
Existing figure and image styles can impose floats, vertical captions, or maximum heights; inspect the computed result and override those styles within the new layout when needed.
Use `article-figure.html` for individual illustrations and `article-gallery.html` for groups. Their shared styles load automatically; no article-specific HTML or stylesheet is needed.

### Reusable figures and galleries
Supply `src`, descriptive `alt`, and the original image `width` and `height`. Optional `title` is plain text and `caption` accepts Markdown, including source links. The image links to `src` by default; set `full` to a larger version if needed. Images load lazily unless `loading="eager"` is supplied.

For a single figure, use the include directly:
```liquid
{% raw %}
{% include article-figure.html
  src="/public/images/saturn/dts/developmental-may-1996-cover.jpg"
  alt="DevelopMental cover announcing the DTS website"
  width="765" height="1000"
  size="document"
  title="Going online in May 1996"
  caption="The launch announcement. [Source newsletter](https://antime.kapsi.fi/sega/files/DTS-0596.pdf), p. 1. Select the image to enlarge." %}
{% endraw %}
```

Capture multiple figure includes and pass them to a gallery:
```liquid
{% raw %}
{% capture equipment_figures %}
{% include article-figure.html src="/public/images/saturn/dts/dts-catalogue-cartdev.gif" alt="CartDev development system" width="235" height="207" title="CartDev" %}
{% include article-figure.html src="/public/images/saturn/dts/dts-catalogue-pbox.gif" alt="Saturn Programming Target Box" width="414" height="288" title="Target Box" %}
{% endcapture %}
{% include article-gallery.html figures=equipment_figures compact=true %}
{% endraw %}
```

Galleries default to two columns; set `columns="3"` for three. All galleries stack on narrow screens. Optional `compact=true` keeps small catalogue images within 220px-high areas without stretching them. For standalone figures, `size="document"` limits width to 620px, `size="photo"` to 700px, and `size="small"` to 320px for low-resolution archive pictures; omit `size` inside galleries to fill the column.
See `pages/consoles/saturn/SegaDTS.md` for examples and `public/css/article-figures.css` for shared styling.

### Storage breakdown figures
Use `storage-breakdown.html` when measured byte ranges make up a ROM, cartridge, disc image, or archive. The include calculates the total and sizes the stacked bar from the byte counts. Its legend keeps each label and count available as text.

Save an ordered YAML list under `_data/`, with a `label` and a non-negative integer `bytes` for each segment. Use one entry per part of the total you want to display. The [PS1 BIOS data](_data/ps1_bios_storage.yml) uses this format.

```yaml
- label: Boot and kernel region
  bytes: 98304
- label: Shell code and libraries
  bytes: 175168
```

Pass the data file and a title to the include.

```liquid
{% raw %}
{% include storage-breakdown.html
  title="SCPH-5501 BIOS ROM"
  segments=site.data.ps1_bios_storage
  caption="Stored sizes for the US v3.0 BIOS." %}
{% endraw %}
```

The optional caption accepts Markdown. Describe how the values were measured and identify any ranges excluded from the total.

---
## For sections about a specific game
<figure>
  <img src="https://www.mobygames.com/images/covers/l/84474-k-c-munchkin-odyssey-2-front-cover.jpg" alt="K.C. Munchkin! Odyssey 2 Cover">
  <figcaption>
    <a href="https://www.mobygames.com/game/27443/kc-munchkin/">K.C. Munchkin! (1981) - Odyssey 2</a>
  </figcaption>
</figure>
When a section is about a specific video game, try to find an image of the box art (e.g. from **MobyGames**) and use the format below to make it more visually appealing. It includes a link to MobyGames for more information when clicking the caption:

```markdown
## Section related to a Game
<figure>
  <img src="https://www.mobygames.com/images/covers/l/84474-k-c-munchkin-odyssey-2-front-cover.jpg" alt="K.C. Munchkin! Odyssey 2 Cover">
  <figcaption>
    <a href="https://www.mobygames.com/game/27443/kc-munchkin/">K.C. Munchkin! (1981) - Odyssey 2</a>
  </figcaption>
</figure>
Text for the section...
```

This saves hosting all the images in this Git repository and links back to **MobyGames**, whose bandwidth we are using for the images.

## Pasted VS Code images
VS Code can create generic files such as `image.png` when an image is pasted into Markdown.
Always replace pasted images named only `image.png` with a descriptive filename.
Do not leave generic `image.png` files in the repository.

For screenshots, photos, and other new images, convert generic pasted PNG files to WebP. Use lossless WebP when the image needs transparency or original pixel-perfect detail.
Use the Markdown alt text as the preferred filename source when it has been filled in.
If the alt text is blank or generic, name the file from the nearest useful heading, caption, or surrounding paragraph context.

For example, `![Trainer Option in Game Studio](image/image.png)` should become a WebP with a meaningful path such as:

```markdown
![Trainer Option in Game Studio](/public/images/GameBoy/Trainer Option in Game Studio.webp)
```

---
## Emoji on left after heading
<div class="emoji">💡</div>
If there is a relevant emoji to represent the section covered by the heading you can use it like so:
```markdown
## Heading for your section
<div class="emoji">📂</div>
Introduction to your section
```

Common emojis that can be used in H4/H5:
* **Comment** - 💬 sections that are mainly commentary on a topic
* **Idea** - 💡 sections that suggest ideas
* **Tool** - 🔧 sections that talk about a tool (e.g IDE, compiler etc)
* **Component / Modular** - 🧩 sections talking about libraries or other components
* **Success** - ✅ e.g a successful step in a tutorial
* **Warning** - ⚠️ Section that warns the reader
* **Error / Stop** - ❌ Section that talks about a particular error message
* **Announcement** - 📢 - Can be used when a section covers a specific announcement from a company or developer
* **Other site** - 🔗 If the section is only talking about another site
* **Time-related section** - 🕒 

Emojis that can be used in any heading but for specific purpose:
* **Contents of a folder** - 📂 Used to highlight that this section talks about a specific folder
* **Contents of a file** - 📄,🖼️,🎧 Used for sections that talk about a specific file
* **Contents of a archive** - 🗜️ Used for sections talking about zip/rar/7z etc archives
* **Contents of physical media** - 💾,💿 Used for sections talking about floppy,cd,bluray etc (try to use a real image of the cd,floppy, game cartridge if you have one)

---
## Sticker Text
{% include sticker-text.html text="STK" color1="#ef548f" color2="#ef8b6d" %}

You can use stickers to break up long sections that don't have relevant images, but keep them short and use them after headings, mainly useful for sections that introduce a file format or acronym, or short company name:
```liquid
{% raw %}
{% include sticker-text.html text="STK" color1="#ef548f" color2="#ef8b6d"  %}
{% include sticker-text.html text="GIF" color1="#0085b6"  %}
{% include sticker-text.html text="SNK" color1="#ef548f"  %}
{% endraw %}
```

---
## Tabs
You can use tabs to show different variations of the same content, for example if the post has a programming example you could have the Typescript source code example in one Tab and a Python source code example in another. Don't use it to contain important post information. 

This is how you use tabs:
```html
{% raw %}
{% capture tab_1_content %}
Contents of Tab 1
{% endcapture %}

{% capture tab_2_content %}
Contents of Tab 2
{% endcapture %}

{% capture example_tabs %}
{% include rr-tab.html title="Tab 1 Title" default=true content=tab_1_content %}
{% include rr-tab.html title="Tab 2 Title" content=tab_2_content %}
{% endcapture %}

{% include rr-tabs.html group="example-group" tabs=example_tabs %}
{% endraw %}
```

Tab content now defaults to a vertically scrollable area with `max-height: 50vh`.
The `maxHeight` argument is optional when you want to override that default, for example `maxHeight="50vw"`.

Here is an example of what it will render:

{% raw %}
{% capture c_code_example %}

# Heading
**Default** - C Code would be here
```c
sleep(1);
```  
{% endcapture %}

{% capture asm_code_example %}
**Assembly** code would be here
{% endcapture %}

{% capture code_example_tabs %}
{% include rr-tab.html title="C Code Example" default=true content=c_code_example %}
{% include rr-tab.html title="Assembly Code" content=asm_code_example %}
{% endcapture %}

{% include rr-tabs.html group="example-group" tabs=code_example_tabs %}
{% endraw %}

---
## Code Cards
When referencing a real source file:
* Use `source-code-card.html` and/or `source-code-card-grid.html` when you are actually showing the contents of a source file, such as its functions, variables, structs, or other internal symbols
* Its best to float the code card to the side of the text with the `rr-code-card-aside` class and use it in sections talking about that source file.
* Don't have the exact same code card in multiple sections of the same article
* Do not use code cards just to summarize what a file is for or what companion files sit beside it - use a table or normal prose for that instead
* The `functions`, `variables`, and `lines` fields on code cards must be exact numeric counts taken from the file contents, not descriptive text or estimates
* If the exact counts are not known yet, leave the card out until the file has been inspected properly enough to count them
* In a code-card item like `type::name::extra`, the final `extra` field is for function arguments only
* For variables and other non-function symbols, leave the final field blank
  Wrong: `- function::SAVE_FILE1::save wrapper for the first editor family`
  Function: `- void::SAVE_FILE1::()`
  Variable: `- int::Log_Format_2HD`
* Prefer these includes over hand-written decorative HTML so the styling stays consistent across the site

### Example floating Code card
```markdown
{% capture sfxdos_core_items %}
- void::press_slit::(FILE *rp, FILE *wp)
- int::fgetw::(FILE *fp)
- struct STACK::bomb[MAXBOMB]
- int::bomb_count
{% endcapture %}

<div class="rr-code-card-aside" markdown="1">
    {% include_cached source-code-card.html title="sfxdos.asm" items=sfxdos_core_items functions="4" variables="8" lines="400" class="rr-file-card-aside" %}
    <div class="rr-code-card-aside-content" markdown="1">
        The heart of the stack is `sfxdos.asm`.
        Its header calls it a `Super Famicom Disk Operation System special version`, programmed by **Y. Nishida** on **29 October 1991**.
    </div>
</div>
```

---
# Technical implementation
This section is for lower level programming details about how some of the features on the site work.

## _includes folder
<div class="emoji">📁</div>
The `_includes` folder contains useful components that can be used in posts, this section talks about the style guides for contributing to them.

### Using comments
<div class="emoji">📝</div>

Use comments using the [liquid syntax](https://shopify.github.io/liquid/tags/template/#:~:text=comment) rather than html comments to describe how to use an include as the html include will be added to every page but this one won't.
```ruby
{% raw %}
{% comment %} The comment will not appear in the generated html {% endcomment %}
<!-- This comment will appear in generated html -->
{% endraw %}
```

---
## Image Lazy Loading
To improve performance, this site uses a custom JavaScript-based lazy loading system for images.
**Lazy loading** ensures that images are only loaded when they are about to enter the viewport, reducing initial page load time.

### How it works
<div class="emoji">⚙️</div>
Any `<img>` element with the class `lazy-load` and a `data-image-full` attribute will be lazy loaded.
The `src` attribute is set dynamically by JavaScript when the image is about to come into view.

You can use it like so:
```html
<img class="lazy-load" data-image-full="/images/highres.jpg" alt="Description">
```
You may set a low-res or placeholder `src` if desired, or leave it blank.
When the image scrolls into view, the script will set `src` to the value of `data-image-full`.

---
## Lightbox Gallery
The site uses a jQuery-based lightbox plugin (`public/js/lightbox.js`) to display images in a modal overlay with optional gallery navigation.

### How it works
<div class="emoji">⚙️</div>

Any image wrapped in an `<a>` tag with a `data-lightbox` attribute will trigger the lightbox when clicked.

By default, all images with the class `postImage` are automatically wrapped in such a link by a script in `_includes/footer.html`.

The lightbox supports galleries: images with the same `gallery` value in their `data-lightbox` attribute are grouped together for navigation.

### How to use
<div class="emoji">📝</div>

Automatic (for images with postImage class):
```html
<img class="postImage" src="/images/example.jpg" alt="Example">
```
These will be auto-wrapped and grouped in a gallery.

### Custom Galleries
You can alson have custom galleries with just specific images like so:
```html
<a href="/images/photo1.jpg" data-lightbox='{"gallery": "holiday2024"}'>
  <img src="/images/thumb1.jpg" alt="Photo 1">
</a>
<a href="/images/photo2.jpg" data-lightbox='{"gallery": "holiday2024"}'>
  <img src="/images/thumb2.jpg" alt="Photo 2">
</a>
```
