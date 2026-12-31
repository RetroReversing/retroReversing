---
permalink: /gba
redirect_from:
  - /gba/
layout: post
title: Nintendo Game Boy Advance (GBA) Reverse Engineering
recommend: 
 - gba
 - gameboy
recommendTitle: All GBA Posts
editlink: ../categories/consoles/GameBoyAdvance.md
category: gba
excerpt: Awesome list of GBA Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Nintendo Game Boy Advance
    url: /gba
tags:
 - gba
updatedAt: '2026-12-24'
---
<!-- cspell:words TDMI -->

# Nintendo Game Boy Advance Reverse Engineering
<img width="721" height="414" alt="Game Boy Advance Playing Mario Kart" src="https://github.com/user-attachments/assets/29660934-30bc-49ed-ab66-2ef802e34eeb" />
The Game Boy Advance launched in 2001 with an ARM7TDMI CPU and a memory map that makes code placement visible in a disassembly. A function in cartridge ROM, external work RAM or internal work RAM can have different access costs, even when the instructions are identical. The resources below connect that hardware to surviving development tools and game-specific reverse engineering.

# Hardware Architecture
Rodrigo Copetti's [Game Boy Advance architecture guide](https://www.copetti.org/writings/consoles/game-boy-advance/) traces the CPU, memory and graphics hardware together. It is a useful overview before consulting register manuals or a game's linker map:

{% include link-to-other-site.html title="Game Boy Advance Architecture - A Practical Analysis" url="https://www.copetti.org/writings/consoles/game-boy-advance/" word1="GBA" word2="Architecture" color1="wisteria" color2="midnight" description="Check out this excellent introduction to the GBA hardware" %}

## GBA SP AGS-CPU-11 Hardware Schematics
The ARM7TDMI is the CPU core; **AGS-CPU-11** names a particular Game Boy Advance SP mainboard revision, not the processor. [Gekkio's board notes](https://github.com/Gekkio/gb-schematics/blob/main/README.markdown#game-boy-advance-sp-ags-001) say the recreated schematic was traced from that revision and should not be assumed to describe every SP board [^6]. It is useful for following physical signals and components, while the programming manual describes software-visible behavior:

[gb-schematics/AGS-CPU-11.pdf at master · Gekkio/gb-schematics · GitHub](https://github.com/Gekkio/gb-schematics/blob/master/AGS-CPU-11/schematic/AGS-CPU-11.pdf)

## Why does a game copy code into internal RAM?
Nintendo's [*AGB Programming Manual*](https://archive.org/download/NintendoGbaManualV1.1/Nintendo%20Gba%20Manual%20V1.1.pdf) maps 256 KB of external work RAM at `0x02000000` and 32 KB of internal work RAM at `0x03000000`. The external region uses a 16-bit bus with wait states; internal RAM has a 32-bit bus [^7]. Cartridge ROM begins at `0x08000000` and appears again in two further regions with separately configurable wait states [^7].

That layout helps explain why a performance-sensitive ARM routine may be copied from ROM into internal RAM at startup. Arm's [GBA toolchain talk](https://www.llvm.org/devmtg/2023-10/slides/techtalks/Stuij-GBA-toolchain-talk.pdf) shows the linker and startup steps: define the memory regions, copy initialized data or code from ROM to RAM, clear uninitialized data, then enter the program [^8]. When tracing a retail ROM, compare an internal-RAM function's bytes with the cartridge image before treating it as code that was generated at runtime.

---
# Cheat Cartridges
GBA cheat devices combine cartridge interception with memory patches. The dedicated guide covers Action Replay, GameShark and CodeBreaker families, master codes, and using cheat addresses as leads for reverse engineering.

{% include_cached link-to-other-post.html post="/gba-cheat-cartridges" description="How GBA cheat cartridges work, with prototype hardware, original documentation and a memory-tracing exercise." %}

---
# Development Kits (Hardware)
{% include_cached link-to-other-post.html post="/game-boy-advance-development-kit" description="For more information on the GBA Development Kit hardware check out this post." %}

---
# Software Development Kits (SDK)

## Official SDK
{% include_cached link-to-other-post.html post="/game-boy-advance-sdk" description="For more information on the Official GBA SDK check out this post." %}

## Compilers
{% include_cached link-to-other-post.html post="/gba-compilers" description="Compare the compilers used for GBA games and learn how to identify the right one for matching decompilation." %}

## Music Library (M4A)
{% include_cached link-to-other-post.html post="/game-boy-advance-sdk-m4a" description="For more information on the GBA Music SDK check out this post." %}

## SDK Demos
{% include_cached link-to-other-post.html post="/game-boy-advance-sdk-demos" description="For more information on the GBA SDK Demo games check out this post." %}

## GAX Sound Engine
Not every game used Nintendo's sound library. Shin'en's GAX engine came bundled with music the studio composed for a project, and it leaves a version string in the ROM that you can search for.
{% include_cached link-to-other-post.html post="/gax-sound-engine" description="How Shin'en's GAX engine stores music, mixes it and can be identified in a ROM." %}

---
# Homebrew porting case studies
[abe's projects](https://www.youtube.com/watch?v=8aK1YYrkRfY) documents an attempt to port Super Auto Pets to the Game Boy Advance. The project is a modern example of adapting a game to the handheld's constraints.

<iframe width="560" height="315" src="https://www.youtube.com/embed/8aK1YYrkRfY" title="I tried to port Super Auto Pets to the Gameboy Advance." loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

---
# Emulation
Much to the annoyance of Nintendo, Game Boy Advance emulators were released before the console was even launched! Developers managed to get their hands on early development kits and managed to build and release the first known GBA emulator known as **GBAEmu** in September 2000 [^1]! It was able to play the official SDK Demo's such as Yoshi's Island [^2].

Nowadays GBA emulators have such high compatibility that pretty much all commercial games work without much trouble even on low end hardware.

---
# Reverse Engineering 

## Reverse Engineering a Gameboy Advance Game: Klonoa
**Bruno Macabeus** has an excellent write up about reverse engineering the GBA game **Klonoa: Empire of Dreams**. The comprehensive guide covers the GBA architecture and ARM assembly, detailing the process of locating level data to build a custom level editor.

{% include link-to-other-site.html url="https://itnext.io/reverse-engineering-a-gameboy-advance-game-complete-guide-c2fca11f9e59" description="Bruno Macabeus details the complete process of reverse engineering Klonoa on the GBA, from understanding the hardware to creating a functional level editor." image="https://miro.medium.com/v2/resize:fit:1200/1*mF6CmjvVxpSvlFykbwbqZw.png" title="Reverse Engineering a Game Boy Advance Game: Complete Guide" %}

## Reverse Engineering a GBA Game: Pokémon Mystery Dungeon
Star Cube Labs has an excellent write up about reverse engineering the Game Boy Advance title *Pokémon Mystery Dungeon: Red Rescue Team*. It covers the fundamentals of the ARM and Thumb instruction sets, setting up a Ghidra workflow for static analysis, and using emulator debugging features to trace game logic and memory values.

{% include link-to-other-site.html url="https://www.starcubelabs.com/reverse-engineering-gba/" description="Star Cube Labs provides a comprehensive, beginner-friendly tutorial on reverse engineering GBA games, using Pokémon Mystery Dungeon as a case study to teach assembly analysis and debugging strategies." image="https://upload.wikimedia.org/wikipedia/en/8/82/Pokemon_Mystery_Dungeon_Blue_Rescue_Team_and_Red_Rescue_Team.png" title="Reverse Engineering a GBA Game" %}


## Figuring out an E-Reader Function
Matt Greer's Blog has an excellent write up about reverse engineering the Nintendo e-Reader's internal compression routines. It covers locating the `DecompressVPKorNonVPK` function within the **ERAPI** table, analyzing the ARM assembly to decipher parameter requirements, and utilizing the built-in VPK0 decompression to optimize storage for homebrew projects.

{% include link-to-other-site.html url="https://www.mattgreer.dev/blog/figuring-out-an-ereader-function/" description="Matt Greer details the reverse engineering of the Nintendo e-Reader's **ERAPI** to access internal VPK0 decompression, allowing for greater data density on homebrew cards." image="https://avatars.githubusercontent.com/u/1289134?v=4" title="Figuring out an E-Reader Function" %}


---
## Distinguishing ARM, Thumb and Literal Pools
The GBA's ARM7TDMI executes ARM and Thumb code.
Selecting the wrong instruction state can turn valid code into a misleading listing.
At a `bx` instruction, inspect the destination register: bit zero selects Thumb when set and ARM when clear [^3].
Arm's [branch and call guide](https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/branch-and-call-sequences-explained) distinguishes these ARMv4T transitions from mechanisms introduced in later architectures [^4].
Do not apply an ARMv5 `blx` recipe to the GBA.

A literal pool is data embedded near code for PC-relative loads.
For example, a Thumb instruction `ldr r0, [pc, #16]` at `0x08000102` loads the word at `0x08000114`: add four to the instruction address, align that PC value down to four bytes, then add the displayed byte offset [^3].
Mark the target as data and inspect its users before extending a function through it.
The word may be an address or constant, not another instruction.

---
### Narrowing and Sign-Extension Clues
The [decomp.wtf ARM guide](https://github.com/i12bp8/decomp.wtf/blob/main/src/decompnet/app/guide/arm.md) highlights shifts and extending loads as useful type evidence [^5].
In this illustrative Thumb sequence, the low byte is retained and sign-extended:

```nasm
lsl r0,r0,#24
asr r0,r0,#24
```

Replacing the arithmetic right shift with a logical right shift would zero-extend the byte instead.
A signed-byte cast is one candidate explanation, but masks, packed values and intermediate conversions can produce similar effects.
Check the value's producers and consumers before changing every related field to a byte type.

Calls to arithmetic support routines are another clue; see [runtime helpers](/compilers#runtime-helpers-reveal-source-operations) before assuming an unfamiliar call is game-specific logic.

---
# All Posts Tagged with GBA
<div>

{% include console.html %}
</div>

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="Game Boy Advance" %}

---
# References
[^1]: Retro Gamer Issue 01 page 62
[^2]: [emulator](https://www.zophar.net/gba/gbaemu.html)
[^3]: [Arm - ARM7TDMI Technical Reference Manual, DDI 0029G](https://documentation-service.arm.com/static/5e8e1323fd977155116a3129), programmer's model and instruction summaries.
[^4]: [Arm - Branch and call sequences explained](https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/branch-and-call-sequences-explained).
[^5]: [decomp.wtf - ARM and Thumb guide](https://github.com/i12bp8/decomp.wtf/blob/main/src/decompnet/app/guide/arm.md).
[^6]: [Gekkio, gb-schematics README, AGS-CPU-11 board notes](https://github.com/Gekkio/gb-schematics/blob/main/README.markdown#game-boy-advance-sp-ags-001).
[^7]: [Nintendo, *AGB Programming Manual*, sections 3.2 and 3.3](https://archive.org/download/NintendoGbaManualV1.1/Nintendo%20Gba%20Manual%20V1.1.pdf).
[^8]: [Arm, GBA toolchain talk, memory layout and linker startup](https://www.llvm.org/devmtg/2023-10/slides/techtalks/Stuij-GBA-toolchain-talk.pdf).
