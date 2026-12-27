---
permalink: /handhelds
layout: post
category: handhelds
title: Handheld Consoles Reverse Engineering
image_: /public/images/Handhelds.jpg
twitterimage_: https://www.retroreversing.com/public/images/Handhelds.jpg
excerpt: Awesome list of Obscure Handheld Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: Handheld Consoles
    url: #
recommend: 
- 3ds
- ds
- gba
- gameboy
- gamecom
- gamegear
- pokemonmini
- psp
- vita
- wonderswan
recommendTitle: All Handheld Posts
editlink: ../categories/consoles/Handhelds.md
updatedAt: '2026-12-09'
tags:
  - 3ds
  - ds
  - gba
  - gameboy
  - gamecom
  - gamegear
  - handhelds
  - pokemonmini
  - psp
  - vita
  - wonderswan
---

# Introduction
Handhelds put very different constraints on game code: a Game Boy cartridge has banking to contend with, while later ARM-based systems bring larger operating systems and media formats. This page links the console-specific hubs and gives the less familiar machines a place alongside them.

---
# Nintendo
Nintendo's handheld platforms are useful reverse-engineering targets because they span simple 8-bit cartridge systems, ARM-based handhelds, dual-screen hardware, and later security-heavy systems.

## Game Boy and Game Boy Color
The Game Boy and Game Boy Color are useful handheld reverse-engineering targets because the hardware is small enough to understand directly, but still has interesting cartridge mappers, boot ROM behaviour, audio quirks, and late-era development toolchains.

{% include_cached link-to-other-post.html post="/gameboy" description="Game Boy and Game Boy Color hardware, development, reverse engineering, file formats, and source code resources." %}

## Game Boy Advance
The Game Boy Advance moved Nintendo's handheld line to a 32-bit ARM CPU while keeping compatibility with earlier Game Boy software. It is especially useful for studying handheld SDKs, ARM and Thumb code, commercial development hardware, and reverse engineering workflows that sit between 2D console-era code and later embedded platforms.

{% include_cached link-to-other-post.html post="/gba" description="Game Boy Advance development hardware, SDK material, emulation notes, and reverse engineering resources." %}

## Nintendo DS
The Nintendo DS added a second screen, touch input, Wi-Fi, and a dual-processor architecture. Those features make it a good platform for file-format research, ROM hacking, and studying how Nintendo's Nitro-era development tools organised game assets.

{% include_cached link-to-other-post.html post="/ds" description="Nintendo DS hardware, SDKs, file formats, homebrew, and ROM-hacking resources." %}

## Nintendo 3DS
The Nintendo 3DS, codenamed CTR during development, was Nintendo's final dedicated handheld-only family before the Switch. Its security model, development hardware, file formats, and early hacking history make it a useful bridge between older cartridge-based handhelds and modern mobile-style game systems.

{% include_cached link-to-other-post.html post="/3ds" description="Nintendo 3DS hardware, development kit, file format, and hacking resources." %}

## Pokemon Mini
The Pokemon Mini was a low profile handheld games console developed by Nintendo's System Development Division (SDD) in partnership with 
**Jupiter Corporation** and released in Japan on December 14th 2001.

{% include_cached link-to-other-post.html post="/PokemonMini" description="For more information about the Pokemon Mini check out this post." %}

---
# Sony
Sony's handheld systems moved portable game development closer to home-console production, with larger SDKs, richer media formats, and stronger platform security.

## PlayStation Portable
The PlayStation Portable brought a much more home-console-like development model to handheld games, with MIPS-based hardware, UMD media, a large official SDK, and middleware-heavy production workflows. It is a good target for studying debug symbols, executable formats, and Sony handheld development tools.

{% include_cached link-to-other-post.html post="/psp" description="PlayStation Portable hardware, SDK, development kit, file format, and reverse engineering resources." %}

## PlayStation Vita
The PlayStation Vita continued Sony's handheld line with ARM-based hardware, dedicated development units, cartridge authentication, and a software stack closer to later PlayStation platforms. It is especially interesting for reverse engineering file formats, security boundaries, and development hardware.

{% include_cached link-to-other-post.html post="/vita" description="PlayStation Vita hardware, development unit, file format, and cartridge authentication resources." %}

---
# Tiger Electronics
Tiger Electronics released the Game.com as a touchscreen handheld in the late 1990s, making it an unusual target compared with the more common Nintendo and Sega handhelds.

## Game.com
Tiger's 1997 Game.com (pronounced "game com") paired cartridges with a touchscreen and built-in organizer functions. Its hardware and development history make a useful comparison with the more familiar Game Boy and Game Gear.

{% include_cached link-to-other-post.html post="/gamecom" description="For more information about the Game.com check out this post." %}

---
# Game Park and Game Park Holdings
Game Park made the GP32; former employees formed Game Park Holdings, which released the GP2X in 2005 [^gamepark-history]. Both attracted homebrew developers, though their software and hardware differ.

## GP32
The South Korean GP32 arrived in November 2001 with an ARM920T processor, a 320 by 240 screen and SmartMedia storage. It could also play MP3s and display electronic books. A community-built SDK opened the way for homebrew before Game Park released its own SDK in 2005 [^gamepark-history].

## GP32 Games
There were 28 commercial games released for the GP32, Wikipedia has a page listing them all:
[List of commercial GP32 games - Wikipedia](https://en.wikipedia.org/wiki/List_of_commercial_GP32_games)

## GP2X
Game Park Holdings followed the GP32 with the Linux-based GP2X in 2005. Its MagicEyes MP2520F system-on-chip combines an ARM920T host with an ARM940T secondary processor. The [GP2X user manual](https://dl.openhandhelds.org/gp2x/uploads/Home/Misc%20Stuff/GP2X-Bedienungsanleitung_1.0.pdf) documents the two 200 MHz cores, 64 MB of RAM, 64 MB of NAND flash and SD storage [^gp2x-manual]. Those details explain why a GP32 binary is not simply a GP2X program, despite the related names.

### Where can GP2X hardware and development material be found?
[Orkie's GP2X developer archive](https://www.gp2x.dev/) gathers board photographs, the MMSP2 databook and early minimal libraries. Its linked [Orcus source repository](https://github.com/devkitPro/orcus) is a raw-hardware development environment built with devkitARM; the [Open2x bootloader](https://github.com/orkie/open2x-bootloader) shows another route into the system below its usual Linux interface [^gp2x-dev]. The [MAME GP2X driver](https://github.com/mamedev/mame/blob/master/src/mame/gamepark/gp2x.cpp) maps the system-on-chip devices, but is explicitly a skeleton, so use the databook when checking register behaviour [^gp2x-mame].

A [2007 Linux.conf.au hardware talk](https://mirror.linux.org.au/pub/linux.conf.au/2007/video/thursday/thursday_1600_lightning_nintendo.pdf) records the contemporary development setup: Linux ran on the ARM920T, the ARM940T was programmable, and the expansion connector exposed serial and JTAG signals [^gp2x-talk]. It is a useful period account of what developers could actually reach, alongside the later hardware documentation.

---
# Bandai
Bandai's WonderSwan line is a useful Japanese handheld case study, with an NEC V30-derived CPU and a compact library that includes several notable RPG and visual-novel releases.

## Wonderswan
The Wonderswan is a classic video game console that was only ever released in Japan (on 4th March 1999).

{% include_cached link-to-other-post.html post="/wonderswan" description="For more information about the Bandai Wonderswan check out this post." %}

---
# Atari
Atari entered the handheld market early with color LCD hardware, giving the Lynx a different technical profile from the monochrome Game Boy era.

## Lynx
The Atari Lynx is a handheld gaming console released by Atari Corporation in September 1989. One of the most significant features of the Atari Lynx was its color LCD screen compared to the Game Boy's monochrome screen.

---
# SEGA
SEGA's handheld hardware sits close to the Master System family, which makes it useful when comparing portable and home-console workflows across related 8-bit platforms.

## Game Gear
The Game Gear was a handheld gaming console that was released by SEGA in 1990, and was notable for its full-color backlit screen and library of classic SEGA games.

{% include_cached link-to-other-post.html post="/gamegear" description="For more information about the Sega Game Gear check out this post." %}

---
# References
[^gamepark-history]: Zaggl et al., ["The Dynamics of Openness and the Role of User Communities: A Case Study in the Ecosystem of Open Source Gaming Handhelds"](https://ris.utwente.nl/ws/portalfiles/portal/253066749/Zaggl_2020_The_dynamics_of_openness_and_the_ro.pdf), timeline and GP32 case study.
[^gp2x-manual]: [GP2X user manual](https://dl.openhandhelds.org/gp2x/uploads/Home/Misc%20Stuff/GP2X-Bedienungsanleitung_1.0.pdf), general specifications.
[^gp2x-dev]: [Orkie's GP2X developer resources](https://www.gp2x.dev/), including the linked Orcus and Open2x projects.
[^gp2x-mame]: MAME, [GP2X driver source](https://github.com/mamedev/mame/blob/master/src/mame/gamepark/gp2x.cpp), marked as a skeleton driver.
[^gp2x-talk]: [Linux.conf.au 2007 handheld hardware talk](https://mirror.linux.org.au/pub/linux.conf.au/2007/video/thursday/thursday_1600_lightning_nintendo.pdf), GP2X hardware and Linux slides.
