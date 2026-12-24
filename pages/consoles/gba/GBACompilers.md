---
layout: post
title: Game Boy Advance Compilers and Their Differences
permalink: /gba-compilers
category: gba
tags:
- gba
- tools
- sdk
placeholderimages:
- /public/images/gba/game-boy-advance-console.webp
- /public/images/gba/prodg-gba-hardware.webp
breadcrumbs:
  - name: Home
    url: /
  - name: Game Boy Advance
    url: /gba
  - name: Game Boy Advance Compilers
    url: '#'
editlink: /consoles/gba/GBACompilers.md
updatedAt: '2026-12-24'
excerpt: 'A reference to GBA compiler families, versions and matching differences, covering Cygnus GCC 2.9, agbcc, old_agbcc, agbcp, ProDG and the GCC 2.96 builds used for Golden Sun.'
---

Most [Game Boy Advance](/gba) decompilation projects rebuild their games with some version of GCC. The usual starting point is the Cygnus compiler from Nintendo's own SDK, which the community preserves as `agbcc`. [SN Systems](/companies/snsystems) sold a separate GCC-based kit called ProDG, and the Golden Sun games match with a later GCC snapshot.

This guide covers the original toolchains, their modern rebuilds and the differences that reach a game's machine code. **A compiler that can target the GBA is not automatically a compiler known to have built a commercial GBA game.** The evidence for each family is stated separately, and private studio builds may exist that nobody has preserved.

---
## Compiler Families at a Glance
Several names below refer to the same underlying source code with small changes. The families differ as follows:

Family or variant | Historical or matching role | Main distinction
---|---|---
Cygnus GCC 2.9-arm-000512 | Shipped with Nintendo's SDK | Original GNUPro source, preserved in several dated revisions
agbcc | Default for most matching projects | Community rebuild of the SDK's Thumb C compiler
old_agbcc | Sound and save libraries; some whole games | The same source with older behavior switched on
agbcc_arm | Functions compiled as ARM code | ARM-mode compiler from the same GCC family
agbcp and old_agbcp | Games written in C++ | C++ front end for the same code generator
Patched agbcc builds | Individual games | Small switches that reproduce a particular revision
ProDG for GBA, GCC 2.95.2 | Commercial kit from SN Systems | Separate GCC build with SN's own assembler
GCC 2.96 snapshot | Golden Sun and The Lost Age | Newer optimizer and an unusual use of register `r4`
Current devkitARM GCC | Homebrew and modern builds | Not expected to reproduce a retail game's bytes

One ROM can contain output from several of these. Pokemon Ruby's build, for example, uses `agbcc` for game code, `old_agbcc` for the music library and different optimization for the flash-save code [^1].

---
## Glossary
These terms explain the differences discussed below:
* <a id="glossary-arm7"></a>**ARM7TDMI** - The GBA's main processor. It runs two instruction sets, ARM and Thumb.
* <a id="glossary-thumb"></a>**Thumb** - Compact 16-bit instructions. Most game code uses them because the cartridge bus is 16 bits wide.
* <a id="glossary-arm-code"></a>**ARM code** - Full 32-bit instructions, often placed in fast internal RAM for interrupt handlers and sound mixing.
* <a id="glossary-interworking"></a>**Interworking** - Code that can return safely to either instruction set. In GCC it is enabled with `-mthumb-interwork`.
* <a id="glossary-literal-pool"></a>**Literal pool** - Constants and addresses stored beside a function and loaded relative to the program counter.
* <a id="glossary-leaf"></a>**Leaf function** - A function that calls no other function, so it normally has no need to save the return address.
* <a id="glossary-lr"></a>**Link register (lr)** - The register that holds the return address after a call.
* <a id="glossary-cc1"></a>**cc1** - The part of GCC that turns preprocessed C into assembly. `agbcc` is a renamed `cc1`, not a complete toolchain.
* <a id="glossary-libgcc"></a>**libgcc** - GCC's helper library. The GBA has no divide instruction, so an ordinary `/` often becomes a call into it.
* <a id="glossary-matching"></a>**Matching** - Recovering source that compiles to exactly the same bytes as the original game.

---
## Cygnus GCC 2.9 and the Nintendo SDK
Nintendo's [Game Boy Advance SDK](/game-boy-advance-sdk) supplied a GNU toolchain from Cygnus Solutions. Its compiler identifies itself as `2.9-arm-000512`. The last part is a date, 12 May 2000, which places it on Cygnus's own ARM branch rather than on a numbered public GCC release [^2].

It is often described as GCC 2.95 because the two are closely related. The label is a useful shorthand, but **the exact version string is `2.9-arm-000512`, so a stock GCC 2.95 build should not be assumed to produce the same output.**

### SDK Revisions Share One Version String
Nintendo issued updates during the GBA's life without changing the string that the compiler reports. The [arm-000512 repository](https://github.com/mid-kid/arm-000512) preserves three source revisions as separate branches [^2]. Comparing the Thumb code generator and main optimizer files in those branches shows the following:

Source revision | Date in package name | Code-generation behavior found
---|---|---
`010110-ThumbPatch` | 10 January 2001 | No memory of long jumps between checks; described by its maintainer as an attempted restoration
`011025-sdk3.1jp` | 25 October 2001 | Remembers that a function needed a long jump, which can add an unnecessary `lr` save
`021206-sdk3.0us` | 6 December 2002 | Adds a safety check to a loop optimization and a `-mlong-calls` option

All three contain `2.9-arm-000512` in their version file. **The version string alone cannot tell you which SDK revision built a game.** The comparison covered `thumb.c`, `thumb.h` and five optimizer files, not every file in the packages [^3].

Later updates are less well preserved. An SDK package named `thumb_patch03-OCT-03.zip` contains replacement `cc1.exe` and `cc1plus.exe` programs. One reconstruction, based on disassembling the shipped compiler, attributes these two changes to 2003 updates [^4]:
* **30 May 2003** - A new rule for simplifying comparisons with shifted values.
* **3 October 2003** - Signed 8-bit and 16-bit values stay signed when held in registers, instead of always being treated as unsigned.

The matching source for those two updates is not in the three preserved branches, so their exact contents rest on that reconstruction.

---
## The agbcc Family
The [pret/agbcc](https://github.com/pret/agbcc) project turns the Cygnus compiler into something that builds on current computers. It began as a tool for the Pokemon decompilations, and most public GBA projects now depend on it or on a fork [^5].

**The name agbcc describes a modern rebuild, not a program that Nintendo shipped.** It takes already preprocessed C and writes assembly. A separate preprocessor, assembler and linker complete the build.

### agbcc, old_agbcc and agbcc_arm
The project builds three C compilers from two source trees:

Program | How it is built | Typical use
---|---|---
`agbcc` | Main tree with default settings | Most game code, commonly `-mthumb-interwork -O2`
`old_agbcc` | The same tree with `OLD_COMPILER` defined | Nintendo's sound and save libraries, and some whole games
`agbcc_arm` | A separate ARM-mode tree | Functions built as [ARM code](#glossary-arm-code)

`old_agbcc` changes several small decisions in the shared source, including register choice and how a missing return value is handled. The names describe an order of behavior. They do not prove that a game using `old_agbcc` is older than one using `agbcc` [^5].

The library split has a simple explanation. The [M4A music library](/game-boy-advance-sdk-m4a) and save routines could be supplied already compiled, so they can preserve an earlier compiler than the game around them. This is why a project may need two compilers even when the studio used only one.

---
### The Extra lr Save in agbcc
The easiest agbcc difference to recognize appears in a small [leaf function](#glossary-leaf) with a branch. This C returns the larger of two values:

```c
int branch_leaf(int a, int b) {
    if (a > b) return a;
    return b;
}
```

Plain `agbcc` saves and restores the [link register](#glossary-lr), although nothing overwrites it:

```text
push {lr}
adds r2, r0, #0
adds r0, r1, #0
cmp  r2, r0
ble  done
adds r0, r2, #0
done:
pop  {r1}
bx   r1
```

With `-fprologue-bugfix`, the function falls from 16 bytes to 12 and ends with a plain `bx lr`:

```text
adds r2, r0, #0
adds r0, r1, #0
cmp  r2, r0
ble  done
adds r0, r2, #0
done:
bx   lr
```

The compiler checks early whether a function might need a long jump, then remembers that first answer after better information is available. The switch stops it remembering. It was added so that games such as Pokemon Pinball: Ruby and Sapphire could match, and `old_agbcc` already behaves this way [^6].

Look at several branching leaf functions before choosing. If they all save `lr`, start with plain `agbcc`. If none do, test `-fprologue-bugfix`, `old_agbcc` and the [Cygnus build](#cygnus-gcc-29-and-the-nintendo-sdk).

---
### agbcp for C++ Games
C++ was used in some GBA games, and `agbcp` pairs a C++ front end with the same code generator. The [Friends of Mineral Town decompilation](https://github.com/StanHash/fomt) uses it. The [Crash Bandicoot XS project](https://github.com/Almamu/CrashBandicootXS-decomp) uses both `agbcp` and `old_agbcp` [^7].

These clues point to C++ in a ROM:
* Tables of function pointers whose entries also hold a pair of 16-bit offsets. This is g++'s older virtual-table layout, used when `-fvtable-thunks` is off.
* Destructors that take a hidden second argument and test its bits before freeing memory.
* Calls through a small wrapper for `new` and `delete`.

C written to imitate those structures can still match. Crash Bandicoot XS was first recovered that way, and its later C++ source describes the original program more directly [^7].

---
### Forks for Individual Games
Some projects needed a compiler behavior that the main agbcc build does not provide. The changes are usually small and selected with an extra option:

Build or switch | Project | What it changes
---|---|---
`-f2003-patch` | [Metroid: Zero Mission](https://github.com/metroidret/mzm) and [Kirby & The Amazing Mirror](https://github.com/jiangzhengwenjz/katam) | Reproduces the May 2003 comparison rule [^8]
`-fsigned-narrow-modes` | [Boktai research fork](https://github.com/akatsuki105/agbcc) | Reproduces the October 2003 treatment of small signed values [^4]
`-mjp-promote` | [Japanese Fire Emblem: The Sacred Stones](https://github.com/laqieer/agbcc/releases/tag/fe8j-v1) | Keeps signed 8-bit and 16-bit values sign-extended [^9]
`-ftst` | [Klonoa: Empire of Dreams](https://github.com/macabeus/kl-eod-decomp) | Uses the `tst` instruction in some music library functions [^10]
`-fno-merge-blocks` | [Jazz Jackrabbit](https://github.com/turboboy215/jazz-gba-decomp) | Turns off a pass that moves neighboring blocks together [^11]

A switch that makes one function match is only a lead. Two projects working on Castlevania: Aria of Sorrow reached different settings: [one](https://github.com/testyourmine/cvaos) passes `-f2003-patch`, while [another](https://github.com/LoadsOfBytes/cvaos-decomp) reports that every file matches without it and that 17 files match only without it [^12]. **Test a compiler switch against the whole game before treating it as part of the original toolchain.**

---
## Games That Match the Cygnus Build Directly
Agbcc is not always the closest match. The [Mario Kart: Super Circuit decompilation](https://github.com/jellees/mksc) runs a `2.9-arm-000512` `cc1` for game code. It uses `old_agbcc` for the save and music libraries [^13].

This build combines two traits that agbcc separates. It avoids the extra `lr` save, like `old_agbcc`, but makes the newer register choices, like `agbcc`. In the [19 examples measured below](#measured-compiler-comparisons), its output was identical to `agbcc -fprologue-bugfix` every time.

A related case is hidden inside some Fire Emblem cartridges. A small program sent over the link cable to read a Fire Emblem: The Binding Blade cartridge has [its own decompilation](https://github.com/StanHash/mgfembp), which asks for the January 2001 Thumb patch build. The [Mobile Adapter library project](https://github.com/mid-kid/libma) uses the same revision [^14].

---
## SN Systems ProDG for GBA
[SN Systems](/companies/snsystems) released ProDG for the GBA in March 2001 as an alternative to Nintendo's kit. It connected a developer's PC to a modified console and worked with Visual Studio. The [GBA development hardware article](/game-boy-advance-development-kit) covers the equipment and its price.

{% include article-figure.html src="/public/images/gba/prodg-gba-hardware.webp" alt="Open ProDG for Game Boy Advance box holding a CD, a user guide and an SN Systems interface card labelled Acclaim" width="1600" height="1200" size="photo" title="ProDG was a complete commercial kit" caption="This kit carries an Acclaim Studios UK property label. It shows who owned the kit, not which games were compiled with it. Photo: [Nicholas Cottrill](https://www.flickr.com/photos/icarusnick/6096215559/in/photostream/)." %}

The ProDG 1.10 compiler, from August 2001, calls itself `2.95.2 SN BUILD v1.02 for Gameboy Advance`. It is therefore a different GCC release from Nintendo's Cygnus compiler. The package includes C and C++ compilers for both Thumb and ARM code [^15].

### Telling ProDG and agbcc Apart
Their output can look very similar, so do not identify ProDG from one short function. In a controlled decompdecomp test, a small program built with ProDG matched exactly under the ProDG profile and did not match under agbcc [^16].

Padding before a [literal pool](#glossary-literal-pool) is a tempting clue, but a weak one. SN's assembler fills the gap with zeros, while the GNU assembler can fill it with a Thumb `nop`. Agbcc explicitly asks for zeros, so both compilers can leave the same padding [^16].

**The sources checked for this guide do not include a retail GBA game confirmed to match ProDG.** Owning a kit, or finding SN Systems' name in a credit list, does not establish the compiler. A set of nontrivial functions that match only with ProDG would be much stronger evidence.

---
## GCC 2.96 and the Golden Sun Games
Golden Sun and Golden Sun: The Lost Age do not follow the usual agbcc pattern. Two projects use a GCC 2.96 development snapshot dated 31 July 2000 for their Thumb code. The first covers Golden Sun, while Alchemy covers both games [^17] [^18]:

Project | Compiler | ARM code and libraries
---|---|---
[goldensun-decomp](https://github.com/Coaltergeist/goldensun-decomp) | [camelot-gcc](https://github.com/Coaltergeist/camelot-gcc), a patched GCC 2.96 | `old_agbcc` for sound and flash code
[Alchemy](https://github.com/PascalPixel/alchemy) | [alchemy-gcc](https://github.com/PascalPixel/alchemy-gcc), a patched GCC 2.96 | GCC 2.95.2 for ARM code; `old_agbcc` for sound and flash code

GCC 2.96 was a development snapshot, not an official GNU release. Both compilers are modern reconstructions built to reproduce the games. Neither is an original program recovered from the developer, Camelot.

### The Unusual Role of r4
Normally a GBA function must preserve `r4` for its caller. Both projects pass `-fcall-used-r4`, which removes that promise. A value that has to survive a call can no longer stay in `r4`, so it moves to another register.

This example keeps values alive across two calls:

```c
extern int helper(int);
int four_live(int a, int b, int c) {
    int x = helper(a);
    int y = helper(b);
    return x + y + c;
}
```

The start of each version shows the difference:

```text
; agbcc
push {r4, r5, r6, lr}
adds r5, r1, #0
adds r6, r2, #0

; GCC 2.96 with -fcall-used-r4
push {r5, r6, lr}
mov  r6, r8
push {r6}
adds r6, r1, #0
mov  r8, r2
```

The second version uses `r8` and never saves `r4`. The complete function grows from 32 to 40 bytes. **If many functions save `r5` and higher registers but never `r4`, test this convention early.** Without the option, GCC 2.96 produced the same bytes as agbcc for this example.

The Lost Age also uses `-mtune=gba` in Alchemy, and some of its overlays use `-Os` instead of `-O2`. The first game does not use that tuning option, so the two games need separate settings [^18].

---
## Measured Compiler Comparisons
Small controlled examples show which differences reach the output. Nineteen short C functions were compiled with each compiler on an Apple Silicon Mac. They cover arithmetic, branches, loops, calls, small integer types and structures.

Every build used `-O2 -mthumb-interwork` unless stated otherwise. Padding was set to zero, so only instructions and stored constants could differ. The unlinked `.text` bytes were then compared [^19]:

Comparison | Identical outputs | What changed
---|---|---
Cygnus 2.9-arm-000512 and `agbcc -fprologue-bugfix` | 19 of 19 | Nothing
`agbcc` and `agbcc -fprologue-bugfix` | 14 of 19 | Five branching leaf functions gain an `lr` save, costing four bytes each
`agbcc -fprologue-bugfix` and `old_agbcc` | 16 of 19 | Register choice, operand order and one missing-return case
`agbcc -fprologue-bugfix` and GCC 2.96 | 4 of 19 | Registers, byte loads, loops and addressing

These totals describe this small test set, not the similarity of complete games. The functions are synthetic, and no game code was used. ProDG and camelot-gcc were not part of the measurement. The Cygnus compiler is a modern source build with fixes for current computers, not the original Windows program.

The [reproduction script](/public/data/gba-compilers/reproduce.py), [source examples and results](/public/data/gba-compilers/experiment.zip), and [SHA-256 hashes](/public/data/gba-compilers/results.json) are available for checking or extending the comparison [^19].

### Loading a Signed Byte
This function reads a signed byte and returns its absolute value:

```c
int signed_byte(const signed char *p, int i) {
    signed char v = p[i];
    return v < 0 ? -v : v;
}
```

Agbcc loads the byte as unsigned, then uses two shifts to restore its sign. GCC 2.96 uses the processor's signed-byte load directly:

```text
; agbcc
adds r0, r0, r1
ldrb r0, [r0]
lsls r0, r0, #24
asrs r0, r0, #24

; GCC 2.96
ldrsb r0, [r0, r1]
```

The shifts are a common sight in agbcc games. They do not mean that the programmer wrote a shift, so `signed char` or `s8` is usually the better first guess.

---
### Choosing a Register for a Constant
Even a one-line multiplication can separate two families. For `x * 100`, both compilers use the same instructions but choose different temporary registers:

```text
; agbcc
movs r1, #100
muls r0, r1

; GCC 2.96
movs r3, #100
muls r0, r3
```

Changing the C may not correct this kind of mismatch. When otherwise correct functions repeatedly differ in the same register choice, check the compiler before rearranging the source.

---
### Returning With or Without Interworking
The `-mthumb-interwork` option changes how a function returns after making a call. Its endings can be compared directly:

```text
; with -mthumb-interwork
pop {r1}
bx  r1

; without -mthumb-interwork
pop {pc}
```

On the [ARM7TDMI](#glossary-arm7), `pop {pc}` cannot switch from [Thumb](#glossary-thumb) to ARM code, while `bx` can. Retail game code commonly uses the interworking form. A small group of functions ending in `pop {pc}` may be library code built with different options [^20].

---
## Compiler, Library or Handwritten Assembly?
Not every function in a ROM came from the game's C compiler. Finding the exceptions early avoids searching for C that never existed.

These patterns deserve a closer look:

Pattern | Likely meaning
---|---
`swi` followed by a return | A small assembly wrapper for a BIOS call
`mov pc, lr` in Thumb code | Handwritten assembly; the tested compilers return with `bx` or `pop`
A branch that relies on flags with no nearby comparison | Often handwritten; agbcc normally emits an explicit `cmp`
Long division, multiplication or floating-point helpers | [libgcc](#glossary-libgcc), which contains both C and assembly
Sound mixer code copied to internal RAM | Usually [M4A](/game-boy-advance-sdk-m4a) ARM assembly, or a third-party engine such as [GAX](/gax-sound-engine)

Treat each pattern as a clue. They come from compiler behavior and scans of particular games, so another compiler or an unusual source file may break the rule [^20].

---
## What Actually Changes the Machine Code?
The compiler's name is only part of the recipe. The following inputs can also cause a mismatch:

Setting | Difference to investigate
---|---
Compiler revision and patches | Register choice, saved registers and optimization decisions
Optimization level | Save-memory code often uses `-O1`, while game code commonly uses `-O2`
Thumb or ARM mode | A completely different instruction set and compiler program
`-mthumb-interwork` | Whether returns use `bx` or load the program counter directly
`-fprologue-bugfix` | Whether branching leaf functions save `lr` unnecessarily
`-fcall-used-r4` | Whether `r4` survives a function call
`-fomit-frame-pointer` | Entry and exit code from `agbcc_arm`
Types and function declarations | Extra shifts for 8-bit and 16-bit values
Local variable order and lifetime | Register and stack-slot choices
Assembler and alignment | Padding between functions and before literal pools

Record these choices for each file or library, not only once for the whole ROM.

---
## Identifying a Game's Compiler
Combine evidence from the ROM with test compilation. These checks move from the quickest clues to the strongest proof:
* **Start with the exact release** - A regional version can use a later compiler revision.
* **Check existing projects** - Read their Makefiles for separate library compilers and per-file options.
* **Set aside known libraries** - Identify M4A, save-memory, BIOS and libgcc code before judging the game compiler.
* **Inspect branching leaf functions** - An unnecessary `push {lr}` points toward plain agbcc behavior.
* **Look at saved registers** - Missing `r4` saves across many functions suggest the GCC 2.96 convention.
* **Compare several nontrivial functions** - Include loops, calls, small integer types and structure access. Very short functions often match every candidate.
* **Verify the linked bytes** - Resolve addresses and stored constants, then rebuild the whole ROM when possible.

Matching one function shows that a compiler can produce those bytes. It does not rule out the others. In the measurements above, four functions were identical under Cygnus, all three tested agbcc settings and GCC 2.96.

For more on interpreting an exact match, see the accuracy guide:

{% include_cached link-to-other-post.html post="/byte-matching-decompilation-accuracy" description="Learn what a byte-for-byte match proves about recovered source code, and what it does not." %}

---
## Running Historical GBA Compilers Today
Most GBA compilers can run without an old PC because their GCC source is available. The practical routes are:

Compiler | Modern execution approach | Limit to keep in mind
---|---|---
`agbcc`, `old_agbcc` and `agbcc_arm` | Build from [pret/agbcc](https://github.com/pret/agbcc) or use its release | Needs a preprocessor, assembler and linker
Cygnus 2.9-arm-000512 | Build from the [preserved source](https://github.com/mid-kid/arm-000512) | Old code needs care on 64-bit computers
`agbcp` | Build the [C++ branch or use its release](https://github.com/notyourav/agbcc) | Needs matching C++ headers and library code
Game-specific agbcc forks | Use the revision requested by the project | Options are not interchangeable between forks
GCC 2.96 | Build camelot-gcc or alchemy-gcc | Each project applies its own patches
ProDG 1.10 | Run the original Windows programs, for example through `wibo` | Keep SN's compiler and assembler together

A successful build is not enough to prove that an old compiler was ported correctly. On a 64-bit computer, `agbcc_arm` has been observed storing incorrect floating-point constants without reporting an error [^21]. Compare known functions before relying on a new host build.

### Compiler Profiles in decompdecomp
[decompdecomp](https://github.com/RetroReversing/decompdecomp) uses separate profiles so that each function can be tested against the right compiler. The source checked on 24 December 2026 includes these GBA profiles [^22]:
* **SDK family** - `agbcc`, `old_agbcc`, `agbcc_arm` and `gcc-arm-000512`.
* **C++ and regional builds** - `agbcp` and `agbcc-fe8j`.
* **GCC 2.96** - `camelot-gcc` and `alchemy-gcc`, with `alchemy-gcc-arm` for ARM code.
* **ProDG** - `prodg-gba-2.95.2` and `prodg-gba-2.95.2-arm`.

---
## Modern GBA Compilers
[devkitARM](https://devkitpro.org/) supplies a current GCC toolchain for homebrew. It is suitable for new programs and for playable, non-matching builds. Pokemon Emerald's decompilation includes a separate `MODERN` build for this purpose [^23].

A modern compiler can produce a working game from the same C while generating different instructions, sizes and addresses. **Use a modern compiler for new development, and the historical one when byte-for-byte accuracy matters.**

For the wider history, see the [C/C++ compiler toolchain reference](/compilers) and the equivalent [Nintendo 64 compiler guide](/n64-compilers).

---
# References
[^1]: pret, [Pokemon Ruby and Sapphire Makefile](https://github.com/pret/pokeruby/blob/5784633ce4/Makefile), compiler and optimization choices for game, M4A and flash code.
[^2]: mid-kid, [arm-000512](https://github.com/mid-kid/arm-000512), GNUPro source shipped with the GBA SDK. Branch names, import history and version files inspected on 24 December 2026.
[^3]: RetroReversing comparison of `thumb.c`, `thumb.h`, `function.c`, `loop.c`, `combine.c`, `unroll.c` and `flow.c` at revisions [3ba84ee4c6](https://github.com/mid-kid/arm-000512/commit/3ba84ee4c6), [77a5e6a9f5](https://github.com/mid-kid/arm-000512/commit/77a5e6a9f5) and [92c16b45be](https://github.com/mid-kid/arm-000512/commit/92c16b45be), ignoring whitespace.
[^4]: akatsuki105, [agbcc commit 9915d1b](https://github.com/akatsuki105/agbcc/commit/9915d1b37558c72cfff1702ae0b545e5ad006759), reconstruction of the May and October 2003 changes. The package name is also recorded in the [GBA SDK article](/game-boy-advance-sdk).
[^5]: pret, [agbcc](https://github.com/pret/agbcc), build script and source inspected at revision `da598c1`.
[^6]: pret/agbcc, [pull request 64](https://github.com/pret/agbcc/pull/64), description and discussion of `-fprologue-bugfix`.
[^7]: Almamu, [Crash Bandicoot XS C++ notes](https://github.com/Almamu/CrashBandicootXS-decomp/blob/2734292293/docs/cplusplus.md), and StanHash, [Friends of Mineral Town](https://github.com/StanHash/fomt/tree/b8471ae065).
[^8]: notyourav/agbcc, [replicated 30 May 2003 change](https://github.com/notyourav/agbcc/commit/eca3e372b); [Metroid: Zero Mission Makefile](https://github.com/metroidret/mzm/blob/master/Makefile) and [Kirby & The Amazing Mirror Makefile](https://github.com/jiangzhengwenjz/katam/blob/master/Makefile).
[^9]: laqieer/agbcc, [fe8j-v1 release](https://github.com/laqieer/agbcc/releases/tag/fe8j-v1). The matching result is reported by the project and was not rebuilt for this guide.
[^10]: macabeus, [Klonoa: Empire of Dreams decompilation](https://github.com/macabeus/kl-eod-decomp/tree/45e66dd20f), README compiler note and per-file options.
[^11]: turboboy215, [Jazz Jackrabbit compiler notes](https://github.com/turboboy215/jazz-gba-decomp/blob/a853455193/docs/STRATEGY.md), `old_agbcc` identification and block-merging evidence.
[^12]: [testyourmine/cvaos Makefile](https://github.com/testyourmine/cvaos/blob/bc23d849d5/Makefile) and [LoadsOfBytes/cvaos-decomp Makefile](https://github.com/LoadsOfBytes/cvaos-decomp/blob/main/Makefile). Project-reported settings; neither ROM was rebuilt for this guide.
[^13]: jellees, [Mario Kart: Super Circuit Makefile](https://github.com/jellees/mksc/blob/3df8932105/Makefile), `CC1` and `AGBCC` definitions.
[^14]: StanHash, [mgfembp README](https://github.com/StanHash/mgfembp), and mid-kid, [libma README](https://github.com/mid-kid/libma).
[^15]: RetroReversing/decompdecomp, [ProDG for GBA kit definition](https://github.com/RetroReversing/decompdecomp/blob/main/src/decompnet/kits/prodggba.py), version and package identification.
[^16]: RetroReversing/decompdecomp, [ProDG alignment experiment](https://github.com/RetroReversing/decompdecomp/blob/main/docs/learnings/finding/prodg-gba-align-fill.md).
[^17]: Coaltergeist, [goldensun-decomp](https://github.com/Coaltergeist/goldensun-decomp/tree/21e2c74b7f) and [camelot-gcc](https://github.com/Coaltergeist/camelot-gcc/tree/1197a543c4), compiler version, patches and build options.
[^18]: PascalPixel, [Alchemy Makefile](https://github.com/PascalPixel/alchemy/blob/66b2ff9e7a/Makefile) and [alchemy-gcc](https://github.com/PascalPixel/alchemy-gcc/tree/062e6b06b4), per-game options and reconstruction notes.
[^19]: RetroReversing, [GBA compiler experiment](/public/data/gba-compilers/experiment.zip), [results and SHA-256 hashes](/public/data/gba-compilers/results.json), and [reproduction script](/public/data/gba-compilers/reproduce.py). Measured on 24 December 2026. The agbcc and GCC 2.96 outputs were repeated with identical hashes; the Cygnus outputs were measured once.
[^20]: RetroReversing/decompdecomp, [compiler findings](https://github.com/RetroReversing/decompdecomp/tree/main/docs/learnings/finding), including returns without interworking, explicit comparisons and handwritten Thumb patterns.
[^21]: RetroReversing/decompdecomp, [agbcc_arm floating-point pool finding](https://github.com/RetroReversing/decompdecomp/blob/main/docs/learnings/finding/agbcc-arm-float-pool-words.md).
[^22]: RetroReversing/decompdecomp, [toolchain registry](https://github.com/RetroReversing/decompdecomp/blob/main/src/decompnet/toolchains.toml) and [GBA compiler guide](https://github.com/RetroReversing/decompdecomp/blob/main/src/decompnet/consoles/gba/guides/agbcc.md).
[^23]: pret, [Pokemon Emerald Makefile](https://github.com/pret/pokeemerald/blob/d2e25d26ed/Makefile), `MODERN` build settings.
