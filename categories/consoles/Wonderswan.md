---
permalink: /wonderswan
layout: post
category: wonderswan
title: Wonderswan Reverse Engineering
image_: /public/images/Wonderswan.jpg
twitterimage_: https://www.retroreversing.com/public/images/Wonderswan.jpg
excerpt: Awesome list of Wonderswan Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Handheld Consoles
    url: /handhelds
  - name: Wonderswan
    url: #
recommend: 
- wonderswan
recommendTitle: All Wonderswan Posts
editlink: ../categories/consoles/Wonderswan.md
updatedAt: '2026-12-30'
tags:
  - wonderswan
---

# Introduction
Bandai released the WonderSwan in Japan on 4 March 1999. Its NEC V30MZ understands 80186-family instructions, but cartridge banking and shared display memory give a disassembly problems that ordinary PC x86 code does not have [^1]. The resources below connect those hardware details with homebrew tools and games.

---
# Homebrew development
[ChibiAkumas](https://www.youtube.com/watch?v=avCZ_jhq-Ks) demonstrates bitmap graphics programming for the WonderSwan and WonderSwan Color in 8086 assembly. The lesson connects the handheld's CPU with a concrete graphics task.

<iframe width="560" height="315" src="https://www.youtube.com/embed/avCZ_jhq-Ks" title="Lesson P10 - Bitmap graphics on the Wonderswan / Wonderswan Color 8086 ASM" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

---
# Hardware

## CPU
The WonderSwan uses a NEC V30MZ at about 3.072 MHz. Its 80186-compatible instructions make an 8086-family disassembler a starting point, though the [V30MZ hardware manual](https://www.ardent-tool.com/CPU/docs/NEC/V20-V30/v30mz.pdf) is better for checking CPU behavior and bus timing [^2].

## Why can the same ROM address show different code?
The V30MZ forms a 20-bit physical address from a segment and offset, giving it a 1 MB address space [^2]. The WonderSwan then adds cartridge banking on top. The [WSdev memory map](https://ws.nesdev.org/wiki/Memory_map) places two 64 KB switchable ROM windows at physical `$20000-$2FFFF` and `$30000-$3FFFF`; mapper ports `$C2` and `$C3` select their banks [^3]. If a call seems to lead to conflicting code, inspect the segment registers and recent mapper writes before labeling either target.

The [Wonderful toolchain's WonderSwan guide](https://wonderful.asie.pl/doc/general/target-wonderswan/) explains the distinction between near pointers, limited to one 64 KB segment, and far pointers that carry a segment as well as an offset. Its small and medium memory models make those choices explicit in homebrew code [^1].

## Where do graphics and sound data live?
The CPU, display and sound hardware share internal RAM: 16 KB on the monochrome WonderSwan and 64 KB on the Color model. Tile maps, tile data and audio waveforms occupy parts of that space rather than separate video and sound memories. The [Wonderful toolchain's platform overview](https://wonderful.asie.pl/wiki/doku.php?id=wswan:platform_overview) lays out the memory and graphics constraints [^4]. When tracking a graphics upload, a write to RAM may be changing tile data the display will read directly.

Both models have four wavetable sound channels. Channel 2 can instead play 8-bit PCM, channel 3 adds sweep, and channel 4 can generate noise. The Color model also adds Sound DMA and Hyper Voice, a separate stereo PCM path to headphones [^4]. Those modes are useful clues when identifying a game's audio driver rather than treating every sample buffer as a wavetable.

---
# Games
The monochrome and Color libraries overlap, and the Color and SwanCrystal models can run monochrome cartridges. The game picks below are a personal starting point for titles that need little Japanese; they are not a technical compatibility table.

## Visual Novels

### Terrors series
The three *Terrors* games lean heavily on Japanese text. Tara A. Devlin's English video readings make their stories easier to follow:
* Terrors 01: [Ghost Inn](https://www.youtube.com/watch?v=vYsG_LdaIow)
* Terrors 02: [Dear Friend](https://www.youtube.com/watch?v=7YwvOPcN2Jw)
* Terrors 03: [The Tiny Haunted House](https://www.youtube.com/watch?v=XusAmjdHp_8)

### Ring Infinity
<iframe width="560" height="315" src="https://www.youtube.com/embed/57_TobJFzEE" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

## B&W Games enjoyable without reading Japanese
These games rely less on reading Japanese, though *Densha de Go!* still benefits from some familiarity with the language:
* Buffers Evolution - Platformer Racing game
* Crazy Climber
* D's Garage 21 Koubo Game Tane o Maku Tori - Puzzle game
* Densha de Go! (Although it is hard to play without some basic japanese) - Train simulator
* Engacho!- Puzzle game
* Final Lap 2000 - Made-7 style Racing
* Fishing Freaks - Bass Rise - Fishing game
* Ganso Jajamaru-kun
* Glocal Hexcite
* GunPey - Puzzle game
* Kaze no Klonoa - Moonlight Museum
* Lode Runner
* Magical Drop
* Makai Mura
* Mingle Magnet
* Moero!! Pro Yakyuu Rookies
* Nice On - Golf Game
* Ou-chan no Oeka-ki Logic - Puzzle Game
* Pocket Fighter - Beat em up
* Puyo Puyo Tsuu - Puzzle game
* Puzzle Bobble - Puzzle game
* Rainbow Islands - Putty's Party
* Rockman & Fotre - Mirai Kara no Chousensha
* Sennou Millennium
* Shin Nihon Pro Wrestling
* Side Pocket - Pool game
* Sliter Link - Puzzle game
* Soccer Yarou! - Challenge the World - Football game
* Space Invaders
* Tare Panda no GunPey - Puzzle game
* Tekken Card Challenge
* Trump Collector - Bottom-Up - Card game
* Trump Collector 2 - Card game
* Turntablist - Rhythm game
* Umizuri ni ikou - Fishing game
* Wasabi Produce - Street Dancer - Rhythm game
* Wonder Stadium

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="WonderSwan" %}

---
# References
[^1]: [Wonderful Toolchain, WonderSwan target guide](https://wonderful.asie.pl/doc/general/target-wonderswan/).
[^2]: [NEC, *V30MZ 16-Bit Microprocessor Core Hardware Preliminary User's Manual*, chapter 3](https://www.ardent-tool.com/CPU/docs/NEC/V20-V30/v30mz.pdf).
[^3]: WSdev Wiki, [WonderSwan memory map](https://ws.nesdev.org/wiki/Memory_map) and [mapper port reference](https://ws.nesdev.org/wiki/Mapper).
[^4]: [Wonderful Toolchain, WonderSwan platform overview](https://wonderful.asie.pl/wiki/doku.php?id=wswan:platform_overview), memory, graphics and sound sections.
