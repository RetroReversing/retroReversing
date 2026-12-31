---
permalink: /hardware/cheatcartridge
layout: post
category: cheatcartridge
title: Cheat Cartridges & Discs
recommend: hardware
recommendTitle: All Hardware Posts
editlink: ../categories/hardware/CheatCartridges.md
breadcrumbs:
  - name: Home
    url: /
  - name: Hardware
    url: /hardware
  - name: Cheat Cartridges & Discs
    url: #
redirect_from:
  - /cheat
  - /cheating
  - /cheatcartridge
  - /cheat-cartridge
  - /cartridge
  - /hardware/cheatdevices
  - /hardware/cheatcartridge/
tags:
  - hardware
---

# Action Replay (Datel)
**Datel** first developed their **Action Replay** cartridges for the **Commodore 64** in 1986 [^2]. The Action Replay line then went on to include products for the NES, Super Nitendo, Nintendo 64, Playstation and various handheld consoles.

Since Datel have produced many chat cartidges and other custom unlicensed console hardware we have split this section into its own page:

{% include_cached link-to-other-post.html post="/companies/datel/" %}

---
## Game Boy cheat devices
[wwwchrismcovellcom](https://www.youtube.com/watch?v=NJZ3keMXKH4) covers the history and use of Game Boy cheat devices. It provides a handheld-specific comparison with the other cheat-cartridge families on this page.

<iframe width="560" height="315" src="https://www.youtube.com/embed/NJZ3keMXKH4" title="Game Boy Cheat Devices - History &amp; Use" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

---
## Game Boy Advance cheat cartridges
On the GBA, a cheat adapter can substitute cartridge reads and redirect execution into a handler that applies memory patches. The platform guide distinguishes the main device families and explains what a cheat address can reveal about game logic.

{% include_cached link-to-other-post.html post="/gba-cheat-cartridges" description="GBA Action Replay, GameShark and CodeBreaker hardware, master codes, save handling and reverse-engineering techniques." %}

---
## GameShark history
[Wrestling With Gaming](https://www.youtube.com/watch?v=h4vs4X66nas) traces the history of GameShark. The video provides context for the cheat-device families discussed alongside [Datel](/companies/datel) and Action Replay hardware.

<iframe width="560" height="315" src="https://www.youtube.com/embed/h4vs4X66nas" title="The Story Of The GameShark - Gaming&#x27;s Most Famous Cheating Device!" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

---
# Multiface (Romantic Robot) (1986)
**Romantic Robot** released their Multiface One for the ZX Spectrum in 1986 [^3] which allowed Memory Dumps similar to save states in modern emulators, cheats could then be applied to these memory dumps with the **POKE** command.

[Vintage Sinclair Archive](https://k1.spdns.de/Vintage/Sinclair/82/Peripherals/Multiface%20I%2C%20128%2C%20and%20%2B3%20(Romantic%20Robot)/) provides a comprehensive directory of technical resources for the **Multiface** series (I, 128, and +3). The archive includes essential reverse engineering data such as **ROM dumps**, hardware **schematics**, and original **user manuals** for these legendary NMI-based hardware debuggers and snapshot devices used on the ZX Spectrum.

{% include link-to-other-site.html url="https://k1.spdns.de/Vintage/Sinclair/82/Peripherals/Multiface%20I%2C%20128%2C%20and%20%2B3%20(Romantic%20Robot)/" description="A file repository containing firmware ROMs, circuit diagrams, and documentation for the Romantic Robot Multiface series, a critical tool for early hardware-level debugging and backup creation on Sinclair systems." image="https://upload.wikimedia.org/wikipedia/commons/8/87/Multiface_One.jpg" title="Multiface I, 128, and +3 Archive" %}

## Romantic Robot Multiface 128 Re-Creation
[Lost Retro Tapes](https://www.lostretrotapes.com/romantic-robot-multiface-128-re-creation/) has a detailed write-up about reverse engineering and re-creating the **Romantic Robot Multiface 128** for the Sinclair Spectrum. 

The author outlines the painstaking process of photographing the original PCB, tracing all component connections and vias with a multimeter to generate a complete KiCad schematic, and then designing a modern, compact PCB layout for fabrication. This recreation provides a fully functional version of the classic game-hacking tool.

{% include link-to-other-site.html url="https://www.lostretrotapes.com/romantic-robot-multiface-128-re-creation/" description="Lost Retro Tapes documents the full hardware reverse engineering and KiCad re-creation process for the iconic Sinclair Spectrum Multiface 128 cartridge." image="https://www.lostretrotapes.com/wp-content/uploads/2023/02/IMG_1010-copy-scaled.jpg" title="Romantic Robot Multiface 128 Re-Creation" %}


---
# Game Genie (Codemasters)
The **Game Genie** was one of the first Cheat Code cartridges to be developed for **home consoles** as they realised their first version for the Nintendo Entertainment System (NES) in 1990.

## Game Genie: History and Functionality
[Gaming Historian](https://www.youtube.com/watch?v=PCvIZ80RIhE) presents a detailed history of the **Game Genie**, a popular cheat device originally developed by Codemasters. The video covers the legal battles between Nintendo and Galoob (the US distributor) over copyright infringement and derivative works, eventually establishing important precedents for fair use in gaming. 

It also briefly explains the technical method of operation: the device intercepts and modifies data signals between the game cartridge and the console (e.g., preventing the "lives" counter from decrementing) to enable cheats like infinite lives.

<iframe width="560" height="315" src="https://www.youtube.com/embed/PCvIZ80RIhE" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

### Legal Court Cases against Nintendo
Nintendo feared that this would either cause harm to their brand or make game piracy even easier and thus decided to sue Galoob Toys and Camerica.
Both companies eventually won the court case after four long years and got a nice bonus out of it: $140 million! This cash injection more than covered their court fees and allowed Codemasters to expand and develop more games [^1].

#### Lewis Galoob Toys, Inc. v. Nintendo of America, Inc.
[Justia](https://law.justia.com/cases/federal/district-courts/FSupp/780/1283/1445354/) hosts the full text of the landmark 1991 U.S. District Court decision that validated the legality of the **Game Genie**. 

The court ruled that the device, which temporarily modifies game data to enable cheats (like infinite lives), does not create an infringing "derivative work" because the changes are not permanent. Furthermore, it established that a consumer's private use of the device to alter their own purchased games constitutes **fair use**, setting a vital precedent for reverse engineering and aftermarket software tools.

{% include link-to-other-site.html url="https://law.justia.com/cases/federal/district-courts/FSupp/780/1283/1445354/" description="The official 1991 ruling in Lewis Galoob Toys, Inc. v. Nintendo of America, Inc. confirmed that the Game Genie's temporary data alteration was fair use and not copyright infringement." image="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Game-Genie-NES.jpg/640px-Game-Genie-NES.jpg" title="Legal Ruling: Galoob v. Nintendo (Game Genie)" %}

---
## How was the Game Genie cartridge developed?
In an interview with **GSHI** (a now defunct website) **Richard Aplin** who worked on the Game Genie line of products as a hardware engineer had the following to say [^4]:
> We had no way to get any info on the hardware or software of the consoles (and we had a very litigious relationship w/Nintendo) , so we did it "the hard way" by **reverse-engineering** them - by literally going to a store, buying a few systems, tearing them apart, and attaching a **logic analyser** to them.
>
> A logic analyser is basically like a digital oscilloscope (shows you what high-speed signals are doing in real time) but typically has lots of separate channels (32-48).
> You connect each channel to signals/chip pins that look "interesting" inside your console, run the analyzer, then spend some time figuring out what all the signals are doing and what the hell is going on.
>
> Once you've got the basic signals figured out (typically you want to figure out the pinout of the cartridge connector) - found the address and data bus of the CPU and the basic control lines (Read, Write, etc) then you've got to the point where you can typically build a 'dev board'.

He then goes on to explain the contents of the dev board:
> We'd build a PCB (with suitable cartridge edge connector on it) that contained an **EPROM**, an **FPGA**, a bunch of **SRAM**, a high-speed parallel port, and typically for fun a 2-line LCD display and some lights.
> The eprom contained whatever boot code was required to get the console booted, then it entered a monitor program where you could remotely view/change the console memory using the parallel port on the board.
> The parallel port always used the ubiquitous "PDS" style interface (PDS= Programmers Development System, at the time a very widely used - and very fast - PC-based cross-assembling system by Andrew Glaister and others) so everything was fairly standard.

## How were Game Genie Codes created officially?
In the same interview **Richard Aplin** explains that they created custom hardware and software running on a Commodore 64[^4]: 
> We usually used a custom PCB that had (typically) a parallel port, a passthru connector for the original cart, and basic byte-replacement hardware. Also a few simple tools running (I think) on a Commodore 64.

This software was presumably very similar to how **Cheat Engine** works, take a dump of memory, loose a life in the game, then take another dump and compare the memory addresses that have changed. 

For the ROM level cheats it would be harder, presumably they would take a full ROM dump and run it through a disassembler as best they could, then see what the program counter's value is at when it writes to the memory address you are interested in and find that in the disassembly.

### The Codemeisters
Also I love this quote from the same interview, it shows just how time consuming it would be to support a whole book of codes for the NES library [^4]:
> They had teams of people making codes (a guy called **Graham Rigby** was the main **Codemeister** - he lived in a room full of nothing but shelves and racks of NES games - he had every NES game in every territory I think)

Presumably they has similar rooms with Game Boy, Game Gear and Sega Mega Drive games stacked high, I wonder what happened to all those games!

---
# References
[^1]: Retro Volume 1 (Page 54)
[^2]: [Action Replay - ReplayResources](https://rr.pokefinder.org/wiki/Action_Replay)
[^3]: [Sinclair User Magazine Issue 047 : Internet Archive](https://archive.org/details/sinclair-user-magazine-047/page/n104/mode/1up?view=theater)
[^4]: [Richard Aplin (Game Genie Developer) - Hackers of Lore Q&A; - GSHI](https://web.archive.org/web/20100616131921/http://www.thegshi.org/?s=qna&id=40)

---
# All Posts tagged with Cheat Cartridges

<div>
{% include console.html %}
</div>
