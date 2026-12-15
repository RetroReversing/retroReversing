---
permalink: /hardware
layout: post
category: hardware
title: Game Console Hardware
breadcrumbs:
  - name: Home
    url: /
  - name: Hardware
    url: /hardware
redirect_from:
  - /console
  - /hardware/consoles
  - /consoles
  - /cpu
  - /playStation-evolution
  - /consolearchitecture
  - /architecture
  - /games/console
  - /hardware-architecture
tags:
- hardware
recommend:
- hardware
- introduction
editlink: ../categories/hardware/hardware.md
updatedAt: '2026-12-12'
---

The chips inside a console are only part of the hardware a game can use. Cartridge boards may add memory mapping, interrupts or even another processor. This hub connects those details to development equipment, retail machines and hands-on hardware investigations.

# Retro Gaming Hardware
Start with the components that determine how a game runs, then follow the links into individual consoles and development kits.

## What is Game Console Hardware Architecture?
A console connects its CPU, memory, graphics and sound hardware through buses and registers. Unlike a PC, those specialized chips usually cannot be upgraded. The cartridge slot can still extend the design: a game board may contain more than ROM.

For a reverser, the useful question is which component responds to an address. A write might change RAM, select a ROM bank or configure a graphics register.

Console and cartridge hardware can also enforce copy protection or region locks. That is why bypasses sometimes require a physical modchip rather than a change to game code.

## Why is this related to Game Reversing?
Hardware explains code that looks odd in isolation. A routine may wait for the display's blanking interval before uploading graphics, or write to a cartridge mapper before jumping into another ROM bank.

An emulator has to reproduce those interactions too. Correct CPU instructions alone will not make a game work if its mapper or timing-sensitive registers behave differently.

---
## Microprocessors
Instruction sets explain what a CPU can execute; bus layouts and memory maps explain what each instruction can reach.


### MOS 6502 (1975+)
Released by **MOS Technology** in 1975, the 6502 became the basis for CPUs used in the NES, Atari 2600 and Commodore 64. The dedicated page covers its instruction set and the variations that matter when reading game code:

{% include_cached link-to-other-post.html post="/6502" %}

### Motorola 68K
Motorola's 68K family appears in the Sega Mega Drive, Atari ST and early Macintosh computers. Its register model and instruction set are a useful contrast with the 6502 family:

{% include_cached link-to-other-post.html post="/68k" %}

### The PowerPC
PowerPC grew from work by Apple, IBM and Motorola. Related processors appear in the GameCube, Wii, Xbox 360 and PlayStation 3, although each machine has its own hardware around the CPU:

{% include_cached link-to-other-post.html post="/powerpc" %}

---
## Development Kit Hardware
Development kits expose a different side of the machine: tools for loading builds, debugging code and testing hardware. Browse the dedicated hub by platform:

{% include_cached link-to-other-post.html post="/hardware/devkits/" %}

---
# Game Specific Hardware

## Game Cartridge Hardware
The cartridge guide explains ROM chips, connectors and the boards that join them to a console:
{% include_cached link-to-other-post.html post="/how-retro-cartridges-roms-worked" %}

---
### How can a cartridge change what a console can do?
On the NES, the MMC3 mapper lets a game switch program and graphics ROM banks. A write to `$8000` selects a mapper register; a write to `$8001` supplies its new value. The chip can also generate an interrupt tied to display scanning, useful for a split screen or status bar [^1]. [NESdev's MMC3 programming guide](https://www.nesdev.org/wiki/Programming_MMC3) explains the register sequence and why interrupt handlers must account for bank switches.

A SNES cartridge can go further. The Super FX (GSU) is a processor on the game board with its own view of cartridge ROM and RAM; the SNES CPU sees its control registers in the `$3000–$3FFF` range [^2]. This is why identifying the cartridge board matters when disassembling a ROM or choosing an emulator core: the same console may run games with different hardware beyond the slot.

---
## Cheat Cartridge Hardware
Cheat cartridges sit between game and console, giving them an opportunity to intercept memory accesses. The linked page collects examples and their hardware:
{% include_cached link-to-other-post.html post="/hardware/cheatcartridge/" %}

---
## Retail Console Hardware

### Evolution Of PlayStation Hardware (PS1 to PS4)
[gameranx](https://www.youtube.com/watch?v=j-eVnP-Om3s) traces Sony's console hardware from the PlayStation to the PS4, including the PS2's Emotion Engine, the PS3's Cell processor and the PS4's x86-64 APU. It gives a quick visual comparison before the platform-specific references below.

<iframe width="560" height="315" src="https://www.youtube.com/embed/j-eVnP-Om3s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>


### Nintendo 64 Console Hardware
The N64 architecture guide follows data through the CPU, Reality Coprocessor and memory:
{% include_cached link-to-other-post.html post="/n64-hardware-architecture/" %}

### SEGA Saturn Hardware
The Saturn page covers its processors, video hardware and the development context around them:
{% include_cached link-to-other-post.html post="/saturn-architecture" %}

### Nintendo Gamecube Hardware
For the GameCube's retail hardware and development tools, start here:
{% include_cached link-to-other-post.html post="/gamecube" description="The GameCube page covers the console hardware, development kit, and related reversing posts." %}

---
# Hardware Reverse Engineering 

## How to Reverse engineer a microchip
The chip-level guide moves from system behaviour to the circuitry that produces it:
{% include_cached link-to-other-post.html post="/how-to-reverse-microchip" %}

## Verilog - Hardware Description Language
Verilog provides a way to describe and test digital circuits, including recreations of older hardware:
{% include_cached link-to-other-post.html post="/verilog" %}

### rePalm: Porting PalmOS to the Fisher-Price Pixter Color
[Dmitry.GR's rePalm project](https://dmitry.gr/?r=05.Projects&proj=27.+rePalm#pixter) describes porting PalmOS 5 to the Fisher-Price Pixter Color. The account follows the cartridge interface, a Sharp ARM7-based chip without an MMU, and the slow memory bus that shaped the port.

{% include link-to-other-site.html url="https://dmitry.gr/?r=05.Projects&proj=27.+rePalm#pixter" description="Dmitry.GR details the process of porting PalmOS to the **Fisher-Price Pixter Color**, including reverse engineering the cartridge interface, overcoming the limitations of the ARM7 SoC, and developing custom hardware drivers." image="https://dmitry.gr/images/rePalm/pixter_boot.jpg" title="rePalm on **Pixter** Color" %}

### AVerMedia Game Capture HD II Firmware
Vladimir Smitka's [AVerMedia Game Capture HD II case study](https://chiptron.eu/reviving-old-unsupported-devices-with-ai-avermedia-game-capture-hd-ii/) starts with UART and U-Boot access, then examines the Linux firmware and control protocol. It shows how that work enabled replacement software for a capture device whose original cloud and mobile app no longer work.

{% include link-to-other-site.html title="Reviving Old Unsupported Devices with AI - AVerMedia Game Capture HD II" url="https://chiptron.eu/reviving-old-unsupported-devices-with-ai-avermedia-game-capture-hd-ii/" description="A detailed reverse-engineering write-up covering the C285 capture device's hardware, firmware access, mobile-app protocol, and custom replacement software." %}

---
# All Posts
{% include console.html %}

---
# References
[^1]: [NESdev Wiki, Programming MMC3](https://www.nesdev.org/wiki/Programming_MMC3)
[^2]: [SnesLab, Super FX / GSU](https://www.sneslab.net/wiki/GSU)
