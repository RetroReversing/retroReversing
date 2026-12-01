---
permalink: /gamecom
layout: post
category: gamecom
title: Tiger Game (dot) com Reverse Engineering
image_: /public/images/Game.com.jpg
twitterimage_: https://www.retroreversing.com/public/images/gamecom/Game.com.jpg
excerpt: Awesome list of Game.com Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Handheld Consoles
    url: /handhelds
  - name: Tiger Game(dot)com
    url: #
recommend: 
- handhelds
- gameboy
recommendTitle: All Tiger Game (dot) com Posts
editlink: ../categories/consoles/Game.com.md
updatedAt: '2026-12-01'
tags:
  - handhelds
---

# Introduction
<img class="wow slideInLeft postImage lazy-load" alt="Tiger Game.Com Handheld" data-image-full="https://github.com/user-attachments/assets/56f2f094-b159-4130-b5f0-8862087dd054" />
Tiger Electronics released the touchscreen Game.com in 1997. Its cartridge games run on a Sharp SM8521 microcontroller, while the built-in software supplies PDA features alongside the game launcher [^1]. Surviving prototypes, emulator source and scattered accounts of the development kit offer different ways into a system with little public developer documentation.

---
# Games

## Castlevania Symphony of the Night
The cancelled *Castlevania: Symphony of the Night* port is one of the most tempting Game.com targets. [Hidden Palace released a prototype in October 2022](https://hiddenpalace.org/News/Happy_Halloween_2022!_Castlevania:_Symphony_of_the_Night_for_the_Tiger_Game.com) with much of the story text present. It is playable, but Hidden Palace says how much of the game was finished is unknown [^2]. The video below shows the port in motion.
<iframe width="560" height="315" src="https://www.youtube.com/embed/6jwtM3EamcQ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

---
# Hardware
The memory map is the quickest way to orient a disassembly. [MAME's Game.com driver](https://github.com/mamedev/mame/blob/master/src/mame/tiger/gamecom.cpp) models the SM8521 as an SM8500-family CPU with four switchable 8 KB ROM windows at `$2000-$9FFF`; `$A000-$DFFF` is video RAM, and `$E000-$FFFF` is extended RAM and I/O [^1]. A jump into `$4000` can therefore reach different cartridge code after a bank change. The driver also models a 200 by 160 pixel LCD and two cartridge slots [^1].

MAME is useful as executable documentation, but its source flags unresolved CPU timing, sound and RS232 behavior. Treat a discrepancy between a game and the emulator as a research lead, not immediate proof that the cartridge is wrong [^1].

## Development Kit Hardware
The only account of Game.com development hardware I have found is in [Racketboy's Game.com guide](https://www.racketboy.com/retro/tiger-game-com-101-a-beginners-guide). It reports:
> Matt Scott, the owner of Byte-Size Sound, was hired as a subcontractor to create audio for specific Game(dot)com games. He later sold his development kit and software for around $700 on eBay in 2006. 

The buyer was Brandon Cobb, whose [*The End of the Game.com*](https://www.diskman.com/presents/gamecom/index.html) collects further material about the handheld.

I have not found photographs of the kit on Cobb's site, and the original eBay listing appears to be gone. The account is a lead for identifying surviving tools, rather than a description of what the hardware contained.

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="Game.com" %}

---
# References
[^1]: [MAME developers, Game.com machine driver and hardware notes](https://github.com/mamedev/mame/blob/master/src/mame/tiger/gamecom.cpp).
[^2]: [Hidden Palace, *Castlevania: Symphony of the Night* Game.com prototype release, 31 October 2022](https://hiddenpalace.org/News/Happy_Halloween_2022!_Castlevania:_Symphony_of_the_Night_for_the_Tiger_Game.com).
