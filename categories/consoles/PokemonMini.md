---
permalink: /PokemonMini
redirect_from:
  - /PokemonMini/
layout: post
category: pokemonmini
title: 'Pokemon Mini'
recommend: PokemonMini
recommendTitle: All Pokemon Mini Posts
editlink: ../categories/consoles/PokemonMini.md
excerpt: Awesome list of Nintendo Pokemon Mini Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Handheld Consoles
    url: /handhelds
  - name: Pokemon Mini
    url: #
updatedAt: '2026-12-10'
tags:
  - pokemonmini
---

# Introduction to the Pokemon Mini
![PokemonMiniConsole](../../public/images/PokemonMini/PokemonMiniConsole.webp)
The Pokemon Mini was a small cartridge handheld developed by Nintendo's System Development Division (SDD) with Jupiter Corporation. It was shown at the Nintendo Show in London in September 2001 [^6] and released in Japan on 14 December that year.

Nintendo had previously worked with the **Jupiter Corporation** on hardware such as the **Pocket Pikachu** which created the foundation for the Pokemon Mini project.

Denyusha also made games for the system, alongside Nintendo SDD and Jupiter.

Despite its innovations and later being emulated on the GameCube, the system struggled to find a market, leading to a small library of games and a dedicated homebrew scene.

## Analysis of the Pokemon Mini
[The Golden Bolt](https://www.youtube.com/@TheGoldenBolt) explores the technical specifications, unique hardware features, and library of the Pokémon mini, Nintendo's smallest cartridge-based system. This analysis covers the console's launch history, its place in the market alongside the Game Boy Advance, and the diverse range of games developed for the portable device.

<iframe width="560" height="315" src="https://www.youtube.com/embed/_Da5CfhH128" title="Pokemon mini - Nintendo's Forgotten Handheld Console - The Golden Bolt" frameborder="0"></iframe>

### The Capabilities of Pokemon Mini
[DidYouKnowGaming](https://www.youtube.com/@DidYouKnowGamin) has a video where they discuss the unique capabilities such as: 
* **Internal Real-Time Clock and Timer** - Capable of keeping track of time even when the system was powered off.
* **Infrared Sensor** - Enabled multiplayer functionality, with at least one game supporting up to 10 players simultaneously.
* **Built-in Rumble Feature** - Provided physical vibration feedback during gameplay.
* **Shock Detector** - An innovative sensor that allowed players to control on-screen Pokémon by physically shaking the device.
* **Battery Efficiency** - Boasted a 60-hour battery life powered by a single AAA battery.

<iframe width="560" height="315" src="https://www.youtube.com/embed/JHSQsxWMWwY" title="The Pokemon Mini: Nintendo's Failed Console - Did You Know Gaming? extra Feat. Dazz" frameborder="0"></iframe>


## Nintendo System Development Division
The Nintendo **System Development Division** (SDD) was a small development team in charge of lower-profile hardware such as the **Pokewalker**, **Pokemotion** and Pokemon Mini [^3]. 

SDD was lead by general manager `Masaru Shimomura` and in charge of the Pokemon Mini project were the two directors `Yoshikazu Mori` and `Shinya Kawada`. 

There were two main Pokemon Mini programmers at SDD, `Daisuke Tsujimura` and `Koji Yoshizaki` who both worked on titles such as **Pokemon Tetris** and **Snorlax's Lunchtime**, along with also working closely with the **Jupiter Corporation** and **Denyusha** to help create games and software for the new handheld [^4]. At least one of them are thanked in the credits of all games released on the Pokemon Mini! So it is safe to say these two were vital in the development of the Pokemon Mini, at least in terms of the software produced for it.

The games SDD developed for the Pokemon Mini are as follows:
* **Pokemon Shock Tetris** - Pokemon themed version of Tetris
* **Snorlax's Lunchtime** - Only released as part of the Pokemon Channel Gamecube game

Employees at SDD responsible for Pokemon Mini programming:
* **Daisuke Tsujimura**
* **Koji Yoshizaki**

## Jupiter Corporation
![Jupiter Corporation Logo](../../public/images/PokemonMini/Jupiter Corporation Logo.png)
Jupiter is a very important company when it comes to the Pokemon Mini, in fact they developed **more than half** of the games available for the console with 6 in total!

Jupiter had a long history working with Nintendo and were trusted licensees of many Nintendo characters after creating game such as **Mario Picross** in as far back as 1995.

They were responsible for the **Pocket Pikachu Color** which was released in November 21st 1999 which can be seen as the predecessor to the Pokemon Mini and likely used very similar technology [^1].

They also released similar projects for non-Nintendo licensed products such as the `Pocket Sakura` which is the same hardware as the Pocket Pikachu but could communicate with the Sakura Wars game for gameboy [^2]!

The games Jupiter developed for the Pokemon Mini are as follows:
* Pokémon Pinball mini
* Pokémon Puzzle Collection
* Pokémon Puzzle Collection vol. 2
* Pokémon Race mini
* Togepi's Great Adventure
* Pokémon Breeder mini

Employees at Jupiter responsible for Pokemon Mini programming:
* **Yoshikazu Mori**  - Pokémon Pinball mini, Pokémon Race mini, Togepi's Great Adventure
* **Hiroyuki Kawaharabayashi** - Pokémon Puzzle Collection, Togepi's Great Adventure
* **Hiraku Kitawaki** - Pokémon Puzzle Collection
* **Masato Furukawa** - Pokémon Race mini

## Denyusha
Denyusha were contracted out by The Pokemon Company to make 3 different games for the Pokemon Mini console, according to their official website they started working with the Pokemon Corporation in June 2001 but had already worked with Nintendo since 1998 [^5].

The games Denyusha developed for the Pokemon Mini are as follows:
* Pichu Bros. mini
* Pokémon Party mini
* Pokémon Zany Cards

Employees at Denyusha responsible for Pokemon Mini programming:
* Go Nagasaka (Pokémon Zany Cards)
* Katsuhisa Okino (Pichu Bros. mini, Pokémon Party mini)

---
# Hardware
The CPU has been described as an off-the-shelf Seiko Epson S1C88, but [community hardware documentation](https://www.pokemon-mini.net/documentation/) describes the Pokemon Mini's processor as a custom design using that instruction set [^9]. The precise relationship to Epson's standard chips is less clear than the old "standard model" description suggested. Its LCD, rumble motor and infrared link give a cartridge program more hardware to coordinate than the console's size suggests.

## Where are the BIOS, RAM and cartridge mapped?
The community's [Pokemon Mini memory map](https://github.com/pokemon-mini/pm-dev-docs/blob/master/PM_Memory.md) places the 4 KiB BIOS at `$000000-$000FFF`, 4 KiB of RAM at `$001000-$001FFF`, hardware registers at `$002000-$0020FF`, and cartridge memory from `$002100` upward [^7]. A write near `$2000` may therefore configure hardware rather than change ordinary game state. Start with this map when a disassembly appears to read code and data from unrelated addresses.

The S1C88 uses bank registers to reach beyond a 16-bit address. In [Shonumi's account of implementing the GBE+ core](https://shonumi.github.io/articles/art25.html), code and data banks are handled separately; an emulator must combine the selected bank with the instruction's address before accessing memory [^8]. That distinction also matters when annotating a ROM: a 16-bit operand alone may not identify the cartridge byte being read.

---
# Game Development

## Official Software Development Kit (Toolchain)
{% include_cached link-to-other-post.html post="/official-pokemon-mini-sdk" description="For an introduction to the official SDK used to create Pokemon Mini games check out this post." %}

## Homebrew SDK
Homebrew developers have built assemblers, disassemblers, emulators and flash cartridges for writing and testing new programs. The [community development documentation](https://github.com/pokemon-mini/pm-dev-docs) is a useful companion to the official SDK article above.

### Flash Cartridge
It is now possible to flash your games onto a development cartridge thanks to the creation of the `Ditto Mini`.

{% include link-to-other-site.html url="http://dittomini.com" description="Flash cartridge for the Pokemon Mini" title="DittoMini" image="http://dittomini.com/images/cartridge_hero.png"  %}

---
# Emulation

## GBE+ Pokemon Mini Core
Shonumi's Edge of Emulation article walks through adding Pokemon Mini support to GBE+.
It covers the emulator work needed for the memory map, S1C88 CPU, interrupt handling, LCD rendering, input, rumble, shock detector, RTC, infrared, and audio.

{% include link-to-other-site.html url="https://shonumi.github.io/articles/art25.html" description="A detailed emulator-development article on implementing Pokemon Mini support in GBE+, including the S1C88 CPU, memory banking, LCD rendering, interrupts, and hardware features such as infrared and rumble." title="Edge of Emulation: Pokemon Mini" %}

## Browser-based Emulator
Scylus's browser-based Minimon emulator includes an S1C88 disassembler and basic debugging tools. Its behaviour may differ from PokeMini or original hardware, so check surprising results against another implementation.

{% include link-to-other-site.html url="https://minimon.scyl.us/" description="An excellent browser-based emulator and debugger for Pokemon Mini games, the first one to support the official S1C88 assembly language" title="Minimon.js by Scylus" %}

---
# Reverse Engineering Pokémon Mini games

## Pokémon Mini ROM disassembler - mindis2
{% include link-to-other-site.html url="https://github.com/pokemon-mini/mindis2" description="Pokémon Mini ROM disassembler with support for the official S1C88 assembly language" title="mindis2 - Pokémon Mini ROM disassembler" image="http://www.retroreversing.com/public/consoles/PokemonMini.webp"  %}

--- 
# ROM Hacking Pokémon Mini games

## Tile and Sprite editing
<img src="/public/images/PokemonMini/Pokemon Mini ROM Image Editing.png" class="wow slideInLeft postImage" />
You can open any Pokemon Mini rom file (`*.min`) in a tool called `Tile Molester` with the Codec setup to be `1BPP`, as Pokemon Mini is only back and white all images are stored as 1 bit per pixed, with black as 0 and white as 1.
    
In the screenshot on the left you can see what initially looks like lots of duplicate tiles, these are infact the Masks used for transparency and you can see the tile they apply to to the right of the mask.


---
# ROM Translations
The Pokémon Mini only had a library of 10 games, and 5 of those were only ever released in Japan! 
Luckily for us a dedicated team of fans have translated the Japanese exclusives into english and are fully playable via flash cart or emulator!

## Pichu Bros. Mini
{% include link-to-other-site.html url="https://www.romhacking.net/translations/4578/" description="Pichu Bros. Mini in english!" title="Romhacking.net - Translations - Pichu Bros. Mini" image="https://www.romhacking.net/translations/pokemin/images/4578titlescreen.png"  %}

## Pokémon Breeder mini
{% include link-to-other-site.html url="https://www.romhacking.net/translations/2937/" description="Pokémon Breeder Mini in english!" title="Romhacking.net - Translations - Pokémon Sodateyasan Mini" image="https://www.romhacking.net/translations/pokemin/images/2937titlescreen.png"  %}

## Pokémon Puzzle Collection vol. 2
{% include link-to-other-site.html url="https://www.romhacking.net/translations/2933/" description="Pokémon Puzzle Collection vol. 2 in english!" title="Romhacking.net - Translations - Pokémon Puzzle Collection Vol. 2" image="https://www.romhacking.net/translations/pokemin/images/2933titlescreen.png"  %}

## Pokémon Race mini
{% include link-to-other-site.html url="https://www.romhacking.net/translations/2928/" description="Pokémon Race Mini in english!" title="Romhacking.net - Translations - Pokémon Race mini" image="https://www.romhacking.net/translations/pokemin/images/2928titlescreen.png"  %}

## Togepi's Great Adventure
{% include link-to-other-site.html url="https://www.romhacking.net/translations/2929/" description="Togepi's Great Adventure in english!" title="Romhacking.net - Translations - Togepi no Daibouken" image="https://www.romhacking.net/translations/pokemin/images/2929titlescreen.png"  %}

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="Pokemon Mini" %}

---
# References
[^1]: [Pocket Pikachu Color! Gold & Silver Together!](http://www.jupiter.co.jp/e/product/game/other/pokepika.php)
[^2]: [Pocket Sakura](http://www.jupiter.co.jp/e/product/game/other/pokesaku.php)
[^3]: [Nintendo System Development - Wikipedia](https://en.wikipedia.org/wiki/Nintendo_System_Development)
[^4]: [Daisuke Tsujimura](https://nintendo.fandom.com/wiki/Daisuke_Tsujimura)
[^5]: [denyu-sha.co.jp - Wayback Machine](https://web.archive.org/web/20021002220556/https://denyu-sha.co.jp/)
[^6]: [Pokemon Mini: Further Details - News - Nintendo World Report](https://www.nintendoworldreport.com/news/6413/pokemon-mini-further-details)
[^7]: Pokemon Mini community, [PM_Memory.md](https://github.com/pokemon-mini/pm-dev-docs/blob/master/PM_Memory.md).
[^8]: Shonumi, ["Edge of Emulation: Pokemon Mini"](https://shonumi.github.io/articles/art25.html), memory management and S1C88 banking.
[^9]: [Pokemon-Mini.net hardware documentation](https://www.pokemon-mini.net/documentation/), reprinting the community's hardware notes.
