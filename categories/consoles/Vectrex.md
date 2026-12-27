---
permalink: /vectrex
layout: post
title: Vectrex
recommend: vectrex
recommendTitle: All Vectrex Posts
editlink: ../categories/consoles/Vectrex.md
category: vectrex
updatedAt: '2026-12-23'
excerpt: Awesome list of Vectrex Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: Vectrex
    url: #
tags:
  - vectrex
---

# Introduction
The 1982 Vectrex draws lines directly on its built-in monochrome CRT. Its 6809 program does not fill a bitmap: it controls the analogue circuitry that moves the beam. For reverse engineering, the service manual's signal path and a disassembly of the built-in ROM are more useful starting points than a conventional tile map [^2] [^3].

---
# Hardware
The CPU and sound chip are digital, but the display depends on a DAC, analogue switches, integrators and deflection amplifiers. The [GCE Vectrex service manual](https://wiki.console5.com/tw/images/a/a7/Vectrex-Service_Manual.pdf) includes a block diagram, circuit description and schematics for following that path [^2].

## Retail Hardware
### How does the Vectrex draw a line?
The 68A09 CPU sends values through an interface chip to an MC1408 digital-to-analogue converter. A multiplexer routes that voltage to the X and Y circuitry; integrators and deflection amplifiers then move the CRT beam. The same DAC is also involved in reading the analogue joystick positions. This shared signal path explains why understanding a vector-drawing routine means tracing more than CPU instructions [^2].

For the circuit in motion, **The Science Elf** walks through the console's unusual design [^1]:
<iframe width="560" height="315" src="https://www.youtube.com/embed/Kg6RwOVS334" title="GCE's Mad Hack of a Console" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### What does the built-in ROM provide to a game?
The console's ROM contains common routines and the built-in game, according to the service manual [^2]. Bruce Tomlin's [annotated BIOS disassembly](https://github.com/technobly/Vectrex-VecForth/blob/master/VecForth/Vectrex/Reference/BIOS.ASM) maps routines such as `Wait_Recal`, which waits for the refresh timer and recentres the vector generators. It is a useful cross-reference when cartridge code calls into the ROM or when an emulator's picture drifts [^3].

## Development Hardware
If you have any information about a Vectrex Development Kit then please let us know, there is almost no information about it on the internet.

---
# All Posts
<div>

{% include console.html %}
</div>

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="Vectrex" %}

---
# References
[^1]: https://www.youtube.com/watch?v=Kg6RwOVS334
[^2]: [General Consumer Electronics, Vectrex Service Manual](https://wiki.console5.com/tw/images/a/a7/Vectrex-Service_Manual.pdf), circuit description and block diagram.
[^3]: [Bruce Tomlin, annotated Vectrex BIOS disassembly](https://github.com/technobly/Vectrex-VecForth/blob/master/VecForth/Vectrex/Reference/BIOS.ASM), `Wait_Recal` commentary.
