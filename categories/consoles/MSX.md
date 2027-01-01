---
permalink: /msx
layout: post
title: MSX
recommend: 
 - msx
 - pc
recommendTitle: All MSX Posts
editlink: ../categories/consoles/MSX.md
category: 'msx'
excerpt: Awesome list of MSX Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: MSX
    url: #
tags:
  - msx
  - pc
updatedAt: '2027-01-01'
---

# Introduction
MSX was a shared home-computer standard, so a game could run on machines from Sony, Panasonic or Philips. For reverse engineering, the interesting question is often which cartridge slot a Z80 address currently exposes. The hardware and programming resources below give that question some context.

---
# MSX
The MSX was a standard introduced by **Microsoft Japan** to make sure no matter which manufacturer build the PC (e.g Sony, Panasonic, Philips) they would all be able to run the same software.

The MSX has a version of BASIC built in which was an extended version of Microsoft Basic, hence the **MSX** name [^1].

The major generations discussed here are:
* **MSX** (October 21st 1983[^3])
* **MSX2** (1985)
* **MSX2+** (1988)
* **MSX Turbo R** (1990)

## Why can the same address contain different code?
The Z80 sees 64 KB, divided on MSX into four 16 KB pages. Each page can expose a different primary slot, and some primary slots are expanded into secondary slots. The [MSX Resource Center's slot guide](https://www.msx.org/wiki/Slots) explains how port `$A8` selects primary slots and how the secondary-slot register at `$FFFF` works [^4]. A disassembler's address alone may therefore be insufficient to identify the ROM bank that supplied an instruction.

For a cartridge that starts automatically, the machine searches for a 16-byte ROM header at `$4000` or `$8000`. Its first two bytes are `AB`; the next word names the `INIT` routine. The [cartridge ROM programming guide](https://www.msx.org/wiki/Develop_a_program_in_cartridge_ROM) describes the boot search and header fields [^5]. These bytes give a concrete starting point when examining an unfamiliar dump.

The [1985 *MSX Red Book*](https://github.com/gseidler/The-MSX-Red-Book) is a contemporary machine-code reference, available in a modern transcription. Its editor notes that internal BIOS routine addresses can differ on later MSX models; fixed BIOS entry points are safer when identifying cross-model calls [^6].

## Introduction to the technology of the MSX
The best video I have found on the MSX is by the Youtuber **Displaced Gamers** where he goes through all the variations of the MSX (MSX2 etc) and explains the hardware limitations and the impressive feats developers managed to accomplish on the systems:
<iframe width="560" height="315" src="https://www.youtube.com/embed/AFRf87SqWrw" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## MSX Games
While the MSX system is most famous for Konami games like Vampire Killer (Castlevania) and Metal Gear there are quite a few games worth playing for the system. What better video to show off the MSX games than the **Game Sack** episode on the topic:
<iframe width="560" height="315" src="https://www.youtube.com/embed/4R779hMGGC4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

## Sony MSX Hardware
Way before the PlayStation or even the Super Nintendo CD, Sony created hardware for playing games in the form of MSX computers [^1]. 
Sony released their HIT-BIT machines which started with the HB-10 which had 16KB of RAM and ranged all the way up to the MSX 2 compatible HB-T600 with 128KB RAM [^2].

[All Sony hardware that they developed - Generation MSX](https://www.generation-msx.nl/company/sony/14/hardware/)

---
# All Posts
<div>

{% include console.html %}
</div>

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platforms="MSX|MSX2" %}

---
# References
[^1]: PSi2 Issue 19
[^2]: [All Sony hardware that they developed - Generation MSX](https://www.generation-msx.nl/company/sony/14/hardware/)
[^3]: [Release date of MSX](https://www.osnews.com/story/137650/a-quick-look-back-at-the-msx-pc-platform-including-microsofts-role-on-its-40th-birthday/)
[^4]: [MSX Resource Center, Slots](https://www.msx.org/wiki/Slots), primary and secondary slot selection.
[^5]: [MSX Resource Center, Develop a program in cartridge ROM](https://www.msx.org/wiki/Develop_a_program_in_cartridge_ROM), ROM header and boot search.
[^6]: Avalon Software, [*The MSX Red Book*](https://github.com/gseidler/The-MSX-Red-Book), 1985; modern transcription and editor's notes.
