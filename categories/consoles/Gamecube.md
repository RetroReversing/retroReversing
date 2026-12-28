---
permalink: /gamecube
layout: post
title: Nintendo Gamecube (Dolphin) Reverse Engineering
recommend: gamecube
recommendTitle: All GC Posts
editlink: ../categories/consoles/Gamecube.md
category: gamecube
excerpt: Awesome list of Nintendo Gamecube Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: Nintendo Gamecube (Dolphin) Reverse Engineering
    url: #
redirect_from:
  - /gc
  - /dolphin
  - /gamecube/
tags:
  - gamecube
updatedAt: '2026-12-14'
---

Nintendo's GameCube launched in 2001 with a PowerPC CPU, custom graphics hardware and optical discs. A disc image offers several ways into a game: its boot program, executable, file table and assets can each reveal different parts of the development process. This hub connects hardware references, game-specific research and tools for following those clues.

---
# Hardware
The CPU, graphics chip and memory system shape the code a GameCube game executes. Development machines exposed extra ways to test that code, while the retail console is the target it had to run on.

## Retail Hardware
[Rodrigo Copetti's GameCube architecture analysis](https://www.copetti.org/projects/consoles/gamecube/) follows the CPU, graphics and audio paths. It is a useful map when a disassembly starts writing to unfamiliar hardware registers.

{% include link-to-other-site.html url="https://www.copetti.org/projects/consoles/gamecube/" description="The website by Rodrigo Copetti is required reading for any information you want to know about the Gamecube console hardware architecture." image="/public/consoles/Nintendo Gamecube.webp" title="Rodrigo Copetti's Gamecube Hardware Architecture"  %}

## Development Hardware
The development-hardware guide covers the machines and media used to load and test builds:
{% include_cached link-to-other-post.html post="/gamecube-development-kit-hardware" description="For information about Nintendo's Dolphin development hardware check out this post." %}

## Unreleased Hardware
In China there were plans to release a version of the Gamecube with DVD playback functionality and additional security. This was to be a sequel to the iQue Player which was a Chinese only Nintendo 64 plug and play device. However half way through development the resources were moved to work on the Nintendo Wii instead.
{% include_cached link-to-other-post.html post="/ique-gamecube" description="For information about iQue/BroadOn's prototype Chinese Gamecube hardware check out this post." %}


---
# Gamecube Games
Before choosing a game to study, look for surviving symbols, prototypes and embedded software. They can change how much of the original structure is visible.

## Games with Debug Symbols
Debug symbols, when preserved, can provide function and variable names that would otherwise have to be inferred from code. The linked catalogue identifies GameCube games with useful symbol information:

{% include_cached link-to-other-post.html post="/gamecube-debug-symbols" description="Check out this post for a list of Gamecube games with debug symbols." %}

## Gamecube Exclusives
The most valuable reverse engineering projects tend to be the **platform exclusives** that have never been re-released as these are the games that can benefit the most from enhancements on modern hardware.

Wikipedia maintains a list of Gamecube exclusives - [GameCube-only games - Wikipedia](https://en.wikipedia.org/wiki/Category:GameCube-only_games)

## Prototype Games
Prototypes can preserve debug information or features absent from retail releases. [Hidden Palace's GameCube prototype index](https://hiddenpalace.org/Prototypes_by_system/Nintendo_GameCube) is a place to compare builds and locate documented releases:

{% include link-to-other-site.html url="https://hiddenpalace.org/Prototypes_by_system/Nintendo_GameCube" description="Hidden Palace has the most complete list of released Gamecube Prototypes and Demos, check it out here." title="List of Nintendo Gamecube Prototypes - Hidden Palace" image="/public/consoles/Nintendo Gamecube.webp"  %}

---
## Games with Emulators ON Gamecube
A few Gamecube games have emulator code built into them either as bonus content (Animal Crossing, Fight Night Round 2) or as the main game (Sonic Mega Collection).

Here is a list of known games that have emulators built in:
* Fight Night Round 2 (uses an emulator called **SNESticle** to play Super Punch Out, ROM file is called SNS4Q0.471 on the Disc, same filename as seen in Nintendo Lot-Check Leaks)

### Fight Night Round 2
The GameCube release of **Fight Night Round 2** includes a playable **Super Punch-Out!!** and a disc file named **SNS4Q0.471**. Its resemblance to Nintendo's internal lot-check naming is a clue that this ROM came through Nintendo, although the filename alone cannot establish its full provenance.

The emulator, **SNESticle**, was written by **Icer Addis**, co-creator of the earlier NES emulator **NESticle**. Its name also appears in executable strings.

**The SNESticle Liberation Project** explored running other SNES ROMs through the emulator. It used a multi-ROM menu and a Python injection script, **fn22snesticle.py**.

Its [development log](https://dataswamp.org/~josk/snesticle/devlog/) records the investigation and its limits.

This drew the attention of Icer who decided to release the full source code for **SNESticle** (PS2 & Dreamcast):
[iaddis/SNESticle: SNESticle source code (circa ~2004)](https://github.com/iaddis/SNESticle)

---
# Game Engines for the Nintendo GameCube
GameCube teams used both licensed technology and engines built in-house. Knowing which one a game used can help identify shared file formats and code across titles.

## Merkury engine by Krome Studios (in-house)
Krome Studios used the **Merkury Engine** for many of its own titles, particularly on the GameCube and other last-generation systems. A programmer for **Krome Studios**, Tony Ball managed to get the engine running on the GameCube hardware only took a couple of weeks, with development running simultaneously with the PlayStation 2 version.

Here are the games that used the Merkury Engine for the GameCube:
* **Ty the Tasmanian Tiger** (2002) - The first in the franchise and a flagship Merkury title.
* **The Adventures of Jimmy Neutron: Jet Fusion** (2003) - Also released on PS2.
* **Ty the Tasmanian Tiger 2: Bush Rescue** (2004)
* **King Arthur** (2004)
* **Ty the Tasmanian Tiger 3: Night of the Quinkan** (2005)
* **The Legend of Spyro: A New Beginning** (2006) - Developed by Krome for the GameCube, PS2, Xbox, and GBA.

If you are interested in learning more we have a specific post about the **Merkury** engine:
{% include_cached link-to-other-post.html post="/krome-merkury-engine" %}

---
# Reverse Engineering
Disc layout, executable formats and compiler output provide different views of the same game. Start with the disc structure before interpreting the PowerPC code.

---
## What is inside a GameCube disc image?
A GameCube disc image begins with a boot header, followed by boot information and an **apploader**. The header stores the offset of the game's main DOL executable at `0x420` and the file system table (FST) offset and size at `0x424` and `0x428`. The apploader loads the program; the FST describes the files a game can read from the disc [^5].

These are separate targets for investigation. **main.dol** contains the boot executable, while the FST leads to archives, video, audio and other assets. [Yet Another GameCube Documentation](https://nakardo.github.io/emu-docs/GameCube/General/yagcd.pdf) lays out the header and FST fields. [Dolphin's disc extractor](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/DiscIO/DiscExtractor.cpp) shows how an emulator exports `boot.bin`, `bi2.bin`, `apploader.img`, `main.dol` and `fst.bin` as distinct files [^5][^6].

---
## Console security
[Modern Vintage Gamer](https://www.youtube.com/watch?v=Uxjl_kD3imQ) explains how GameCube security was defeated. The video provides context for the platform's disc formats, homebrew tools and reverse-engineering workflows.

<iframe width="560" height="315" src="https://www.youtube.com/embed/Uxjl_kD3imQ" title="How the Nintendo GameCube Security was defeated | MVG" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

## GameCube specific File Formats
The file-format guide lists disc-image formats and examples of files found inside games:
{% include_cached link-to-other-post.html post="/gamecube-file-formats" description="Check out this post for a list of Gamecube file formats." %}


---
## Recognising PowerPC Compiler Patterns
Ordinary C arithmetic can look elaborate in a PowerPC disassembly.
The [decomp.wtf PowerPC guide](https://github.com/i12bp8/decomp.wtf/blob/main/src/decompnet/app/guide/ppc.md) provides recognition clues; use instruction semantics to test each interpretation rather than assigning an original C type from one opcode [^1].

These patterns are useful starting points for the GameCube's integer and scalar floating-point code [^2]:

Pattern | Interpretation to test
---|---
`clrlwi r3,r3,24` | Keep the low eight bits, as in a mask or an unsigned-byte conversion
`cmpw` versus `cmplw` | Signed versus unsigned comparison at this operation
`cntlzw` followed by a right shift of five | Produce one for a zero input and zero otherwise
`fctiwz`, followed by a store and integer load | Convert floating point to a signed integer with truncation toward zero, then transfer the result
`frsp` | Round a floating-point register value to single precision

For example, this illustrative sequence computes a zero test into `r3`:

```nasm
cntlzw r3,r4
srwi   r3,r3,5
```

A zero 32-bit input has 32 leading zero bits; any nonzero input has at most 31.
Shifting that count right by five gives a value equivalent to `r4 == 0`.
This identifies the operation, not whether the programmer wrote `!x`, a comparison or a conditional expression.

---
### Floating-Point Expressions Need Extra Care
An integer-to-floating-point conversion may construct a double-precision bit pattern in memory and subtract a bias.
The constants can look like unrelated game data until the surrounding stores and floating-point load are traced [^1].

The `fmadds` instruction combines multiplication and addition with a single rounding to single precision.
It can implement an expression shaped like `a * b + c`, but separate multiply and add instructions can round differently [^3].
Preserve operand order and check the compiler's floating-point settings when matching.
Likewise, `frsp` establishes a rounding operation; it does not alone prove there was a source-level `double` variable.

Compare these candidates with the [matching-decompilation workflow](/decompilers#troubleshooting-matching-decompilation), keeping the project's compiler and flags fixed while testing expression changes.

---
## Runtime Thunks and Register Inputs
Some runtime helpers use inputs outside the ordinary C argument registers.
The [decomp.wtf tests](https://github.com/i12bp8/decomp.wtf/blob/main/tests/test_handwritten.py) include a CodeWarrior member-function-pointer dispatch helper, `__ptmf_scall`, that reads a descriptor through `r12` before assigning that register [^4].

Trace the caller's setup of `r12` and the helper's loads before declaring an ordinary C function prototype.
A wrapper that adjusts an object pointer and branches indirectly may implement language runtime machinery rather than game logic.
Compare against the project's runtime library before attempting an independent reconstruction.

For general checks, see [function boundaries and unusual calling conventions](/disassemblers#check-function-boundaries-and-unusual-calling-conventions).

---
# All Posts
<div>

{% include console.html %}
</div>

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platforms="GameCube|Nintendo GameCube" %}

---
# References
[^1]: [decomp.wtf - PowerPC guide](https://github.com/i12bp8/decomp.wtf/blob/main/src/decompnet/app/guide/ppc.md).
[^2]: [IBM AIX 7.1 Assembler Language Reference](https://www.ibm.com/docs/ssw_aix_71/assembler/assembler_pdf.pdf), instruction entries for clrlwi, cmp, cmpl, cntlzw, fctiwz and frsp.
[^3]: [IBM - Floating Multiply-Add instruction](https://www.ibm.com/docs/en/aix/7.1.0?topic=set-fmadd-fma-floating-multiply-add-instruction).
[^4]: [decomp.wtf - CodeWarrior runtime-helper fixtures](https://github.com/i12bp8/decomp.wtf/blob/main/tests/test_handwritten.py).
[^5]: [Yet Another GameCube Documentation, DVD structure and apploader](https://nakardo.github.io/emu-docs/GameCube/General/yagcd.pdf).
[^6]: [Dolphin, DiscExtractor.cpp](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/DiscIO/DiscExtractor.cpp).
