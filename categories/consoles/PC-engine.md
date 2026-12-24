---
layout: post
permalink: /pc-engine
title: PC-Engine
breadcrumbs:
  - name: Home
    url: /
  - name: PC-Engine
    url: #
editlink: ../categories/consoles/PC-engine.md
_image: /public/images/consoles/PC-Engine.jpg
_twitterimage: https://www.retroreversing.com/public/images/consoles/PC-Engine.jpg
tags:
 - pc-engine
 - introduction
recommend:
 - pc-engine
 - introduction
updatedAt: '2026-12-24'
---

# Introduction to the PC-Engine
NEC and Hudson Soft's PC Engine, sold as the TurboGrafx-16 in North America, pairs a 65C02-derived CPU with dedicated video hardware. Its thin HuCards and later CD-ROM² games make this a useful system for studying both banked cartridge code and BIOS calls into a disc add-on. **Sakharu Baguette's documentary** traces the console's different fortunes in Japan and the US [^1].

<iframe width="560" height="315" src="https://www.youtube.com/embed/ow13aO1OmJM?si=ZbrFdQnzaX3oSFsF" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

## How were games distributed for the PC-Engine?
HuCards are thin ROM cartridges that plug into the console's card slot. The CD-ROM² add-on introduced disc games, but those still depended on a System Card in the HuCard slot to supply CD BIOS routines [^3]. For a reverser, the HuCard and the disc are different sources of code and data.

## How did the PC Engine work?
**Retro48K** walks through the hardware in this video:

<iframe width="560" height="315" src="https://www.youtube.com/embed/ngpq_uuMQhw?si=IcOjh75ucSOqbKku" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

## What CPU did the PC-Engine use?
The PC-Engine used the 8-bit **Hudson Soft HuC6280**, an enhanced **65C02** derivative running at selectable 1.79 or 7.16 MHz. It added a memory management unit for bank switching, integrated timers and IRQ handling, and simple I/O functions, making it a compact but efficient control CPU for the system.

### How does a game reach more ROM than a 16-bit address can hold?
The HuC6280 sees a 64 KB logical address space divided into eight 8 KB pages. Each page has a memory page register (`MPR0`–`MPR7`) selecting a physical bank; `TAM` writes a register and `TMA` reads it. Warren Wilkinson's [emulator design guide](https://zeograd.com/c_download/94/designdoc.pdf) documents the map and instructions [^4]. When tracing a jump or data load in a disassembly, check the current MPR values: the same CPU address can refer to a different ROM bank after a `TAM`.

### Why does a CD game call code in a HuCard?
The CD-ROM² System Card provides BIOS routines for the drive. A [cross-version analysis of the System Card jump table](https://www.stum.de/2025/pcenginebiosoffsets/) shows that a call such as `JSR $E00C` reaches `cd_seek` through a stable entry point, while the routine's actual address differs between card revisions [^3]. That distinction helps identify CD BIOS calls without treating every address inside the System Card as a game function.

---
# Hardware

## Retail Hardware
For the CPU, video chips, sound and memory together, see [Copetti's PC Engine architecture analysis](https://www.copetti.org/writings/consoles/pc-engine/).

{% include link-to-other-site.html url="https://www.copetti.org/writings/consoles/pc-engine/" description="Copetti.org has an excellent page on the Hardware and how it works"  title="PC-Engine Hardware Architecture - A Practical Analysis" %}

## Consumer Development Hardware

### Develo box
The **Develo box** was a development kit sold to consumers allowing development of PC-Engine software via either an interface that can connect to either the MSX or PC-9801 [^2]. It was created by **Tokuma Shoten Intermedia**.

From the book "The untold history of Japanese Game Developers Volume 2" we can see a photo of the Develo Box in action:
<img width="593" height="360" alt="Develo Box connected to a PC-Engine" src="https://github.com/user-attachments/assets/272ba723-7527-4897-94c8-48391ac121c5" />

There were two books released for the plaform, one for assembly language and the other for basic, you can find out more on [Develo Books](http://www.interlog.com/~daves/develo.html)
<img width="1110" height="846" alt="Assembly Language Develo Book beside the Develo Box" src="https://github.com/user-attachments/assets/f9ea96aa-e9fe-495d-91d7-6f0d68c98547" />

For more images of the Develo Box check out the page on **Generation MSX**:
[Tokuma Shoten Intermedia - DEVELOでべろBOX - Generation MSX](https://www.generation-msx.nl/hardware/tokuma-shoten-intermedia/develobox/media/1708/)

---
# Sound on the PC-Engine
Interview with **Takayuki Hirono** where he explains the differences between the sound capabilities of the Famicom compared to the PC-engine:
[An Interview with 8ing and developers from Compile and TechnoSoft - YouTube](https://www.youtube.com/watch?v=_gop6t8B4HY)

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platforms="PC Engine|TurboGrafx-16" %}

---
# References
[^1]: [The PC-Engine Chronicles, the unexpected success of an unusual console - A TurboGrafx-16 Documentary](https://www.youtube.com/watch?v=ow13aO1OmJM)
[^2]: [Tokuma Shoten Intermedia - DEVELOでべろBOX - Generation MSX](https://www.generation-msx.nl/hardware/tokuma-shoten-intermedia/develobox/1708/)
[^3]: [PC Engine CD-ROM² BIOS method offsets](https://www.stum.de/2025/pcenginebiosoffsets/), System Card jump-table comparison.
[^4]: [Warren Wilkinson, *Creating an Emulator for Turbo Graphx Systems*](https://zeograd.com/c_download/94/designdoc.pdf), version 0.2 (2005), section 2.1.2.
