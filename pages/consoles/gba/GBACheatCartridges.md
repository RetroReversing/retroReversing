---
layout: post
title: Game Boy Advance Cheat Cartridges
tags:
- gba
- hardware
- cheatcartridge
- reverseengineering
category: gba
placeholderimages:
- /public/images/gba/cheat-cartridges/xploder-advance-sp.webp
- /public/images/gba/cheat-cartridges/action-replay-clear-cartridge.webp
permalink: /gba-cheat-cartridges
breadcrumbs:
  - name: Home
    url: /
  - name: Game Boy Advance
    url: /gba
  - name: Cheat Cartridges
    url: "#"
editlink: /pages/consoles/gba/GBACheatCartridges.md
updatedAt: '2026-12-31'
excerpt: How GBA Action Replay, GameShark and CodeBreaker cartridges use bus interception and memory patches, and what their cheats reveal about game code.
---
<!-- cspell:words Xploder watchpoint watchpoints Catz -->
Cheat cartridges for the [Nintendo Game Boy Advance](/gba) sit between the handheld and a game cartridge.
They include [Datel's](/companies/datel) Action Replay, early GameShark Advance, CodeBreaker and Xploder [^1].

For reverse engineering, a cheat is a useful lead: it connects an address or operation to an observable game behavior.
Understanding how the device applies that change helps distinguish a health variable from a display copy, and a memory patch from a change to program instructions.

{% include article-figure.html src="/public/images/gba/cheat-cartridges/action-replay-gbx-advertisement.webp" alt="Orange Action Replay GBX advertisement showing the purple adapter, packaging, PC disc and cable" width="1808" height="1202" size="photo" title="Action Replay GBX as a complete package" caption="Datel's advertisement pairs the cartridge with PC software and a cable. Scan reproduced from the [Datel hardware collection](/companies/datel#action-replay-gbx); [original scan](https://github.com/RetroReversing/retroReversing/assets/40120498/8b589195-2a74-4363-be19-0d1825aada7a)." %}

---
## Key terms
These terms distinguish the game data from the machinery used to modify it:

* <a id="glossary-rom"></a>**ROM** - Read-only memory holding the game's program and assets in the cartridge.
* <a id="glossary-ram"></a>**RAM** - Writable working memory used while the game runs. A saved game is a separate form of persistent storage.
* <a id="glossary-hook"></a>**Hook** - A point where execution is redirected into the cheat device's handler before returning to the game.
* <a id="glossary-master"></a>**Master code** - Also called an enable or `(m)` code. Per-game setup information, commonly used for game identification and hooking.
* <a id="glossary-watchpoint"></a>**Watchpoint** - A debugger stop condition triggered by access to a memory location.

---
## Which cartridge family is it?
The brand name alone is an incomplete description of a cheat format.
[GameHacking.org's GBA guide](https://wiki.gamehacking.org/Hacking_Game_Boy_Advance) treats the original GameShark Advance and Action Replay v3 as separate engines with different capabilities [^2].

The table separates the code families from their developer and retail branding:

Family | Developer and retail branding | Technical context
---|---|---
GameShark Advance / Action Replay v1-v2 | [Datel](/companies/datel); InterAct sold the early US GameShark [^5] [^11]. | The early Datel family. Its operations include writes of several widths, conditional execution and limited ROM patching [^2].
Action Replay v3 | Datel, using the Action Replay brand [^3]. | A later engine with a substantially expanded operation set. Treat its code lists as version-specific [^2].
CodeBreaker / Xploder | Future Console Design developed Xploder; Pelican sold CodeBreaker in the US, while Blaze / Fire International used the Xploder brand [^12] [^13]. | A separate family documented by GBATEK. Its code syntax should not be assumed interchangeable with Action Replay [^1].

The photographs below compare the external case designs, starting with an Xploder Advance SP.
The looped GameShark is a later Mad Catz model, distinct from the early InterAct / Datel family in the table [^14].
Case labels help identify the product, but do not establish the firmware version.

{% capture gba_cheat_cartridge_figures %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/xploder-advance-sp.webp" alt="Black and translucent Xploder Advance SP cartridge with a front-facing game socket and visible circuit board" width="1199" height="1286" title="Xploder Advance SP" caption="The game socket sits above the translucent lower shell. Photograph supplied for this article." %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/action-replay-clear-cartridge.webp" alt="Clear Datel Action Replay GBA cartridge with a red AR badge and visible circuit board" width="1280" height="1280" title="Datel Action Replay" caption="A clear-case GBA Action Replay. Photograph from the [J2Games product archive](https://j2games.com/products/action-replay-advance-gameboy-advance)." %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/gameshark-mad-catz-loop-cartridge.webp" alt="Translucent loop-shaped GameShark cartridge with a yellow shark badge and a black hinged section" width="1027" height="1027" title="Later Mad Catz GameShark" caption="The loop-shaped design belongs to the later GameShark range. Photograph from [Power Up Gaming](https://www.powerupgaming.ca/products/gameshark-for-game-boy-advance-sp)." %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/codebreaker-pelican-cartridge.webp" alt="Translucent blue Pelican CodeBreaker Advance cartridge with a black Code Breaker label" width="200" height="266" title="Pelican CodeBreaker" caption="A small archive photograph of the GBA CodeBreaker from [VGCollect](https://vgcollect.com/item/70405)." %}
{% endcapture %}
{% include article-gallery.html figures=gba_cheat_cartridge_figures compact=true %}

In April 2003, [Datel's Action Replay announcement](https://www.nintendoworldreport.com/pr/8504/datel-reveals-action-replay-for-gba) advertised support for Pokemon Ruby and Sapphire, manual code entry, and a PC connection for downloading codes.
This is useful dated evidence of the product's software and support ecosystem, rather than a specification for every cartridge sold under either brand [^3].

When preserving a device, retain its firmware version, label photographs, manual and associated PC software alongside the code database.
That context makes a report such as "works on GameShark" much more useful.

---
## Variants and retailer editions
Products sharing a cheat-device brand can differ in function, supported games or retail presentation.
The following examples distinguish GBA variants from an earlier Game Boy retailer edition.

### GBA save-state and game-series editions
The **Xploder Action Reloader** captures and restores a running GBA game, rather than using the code-entry workflow of Xploder Advance.
The [GAMEBOY-ADVANCE.net review](https://www.gameboy-advance.net/accessories/action-reloader-xploder.htm) describes a capture slot and storage for seven real-time saves [^16].
This makes it a different kind of tool despite the shared Xploder name.

**Action Replay Ultimate Codes for use with Pokemon** is an example of a game-series edition.
The [archived Best Buy product listing](https://www.bestbuy.com/site/datel-action-replay-ultimate-codes-for-use-with-pokemon/8177466.p?skuId=8177466) identifies it as a Datel GBA product with cheats for selected Pokemon games, including Emerald, Ruby and Sapphire [^17].
The packaging's supported-game list is useful evidence when identifying such an edition.

{% capture gba_cheat_variant_figures %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/xploder-action-reloader-kit.webp" alt="Small archive photograph of an Xploder Action Reloader tin, instruction booklet and cartridge" width="200" height="176" title="Xploder Action Reloader" caption="GBA capture-and-restore hardware with its tin and booklet. Original low-resolution photograph from the [GAMEBOY-ADVANCE.net review](https://www.gameboy-advance.net/accessories/action-reloader-xploder.htm)." %}
{% include article-figure.html src="/public/images/gba/cheat-cartridges/action-replay-ultimate-codes-pokemon-box.webp" alt="Action Replay Ultimate Codes for use with Pokemon retail packaging marked for GBA and SP" width="200" height="236" title="Action Replay Ultimate Codes" caption="Pokemon-branded GBA / SP packaging. Small archive image from [VGCollect](https://vgcollect.com/item/74932)." %}
{% endcapture %}
{% include article-gallery.html figures=gba_cheat_variant_figures compact=true %}

---
### HMV Xploder Lite for Game Boy and Game Boy Color
The [HMV-branded example in this seller listing](https://www.ebay.co.uk/itm/377310471799) has a yellow Xploder Lite cartridge with pink HMV markings, matching packaging and a Blaze booklet.
The listing identifies the platform as Game Boy Color [^15].
It is a related example from the earlier [Game Boy](/gameboy) line, so keep that platform distinction when comparing it with the GBA Xploder Advance and Advance SP.
The photograph documents its retail branding; it does not establish a different firmware or cheat engine.

{% include article-figure.html src="/public/images/gba/cheat-cartridges/xploder-lite-hmv-game-boy-color.webp" alt="Yellow HMV-branded Xploder Lite cartridge beside its HMV box, Blaze booklet and paper inserts" width="500" height="375" size="small" title="HMV-branded Xploder Lite" caption="An earlier Game Boy / Game Boy Color product with retailer-specific branding. Photograph from [GamingShed's eBay listing](https://www.ebay.co.uk/itm/377310471799)." %}

---
## How the hardware changes a running game
For [ROM](#glossary-rom) substitution, hardware supplies a replacement value at a selected cartridge address without rewriting the game's chip [^1].

A [hook](#glossary-hook) gives the cheat handler execution time.
GBATEK describes hooks at cartridge instructions executed repeatedly, often in input-handling code.
The device redirects execution, applies [RAM](#glossary-ram) patches, then returns control to the game [^1].

The prototype photograph below shows the physical work behind that adapter: a cartridge socket, a console edge connector and a large board with wired modifications.
It establishes the prototype's layout, but the photograph alone does not establish the function of every chip or how a retail revision implements its patches.

{% include article-figure.html src="/public/images/gba/cheat-cartridges/action-replay-gbx-prototype.webp" alt="Magazine photograph comparing an Action Replay GBX prototype circuit board carrying F-Zero with a purple enclosed unit" width="1888" height="1060" size="photo" title="From prototype board to enclosed adapter" caption="GBX magazine, issue 2, pictured the Action Replay GBX prototype beside an enclosed design. Scan and issue attribution preserved on the [Datel page](/companies/datel#action-replay-gbx); [original scan](https://github.com/RetroReversing/retroReversing/assets/40120498/2d84e531-36ca-4462-ab85-0a64b3f2784a). Select the image to inspect the board." %}

---
## Why master codes and game revisions matter
A [master code](#glossary-master) configures the cheat engine for a particular game.
The [Action Replay MAX GBA / MAX Drive DS manual](https://uk.codejunkies.com/support_downloads/ARMAX_GBA_DS_English.pdf) states that each game needs an `(m)` code and that it cannot be disabled in the code list [^4].

### What does the master code configure?
GBA enable codes commonly describe game verification and a [hook](#glossary-hook) location.
The hook selects a repeatedly executed cartridge instruction where the device redirects the CPU into its handler, applies [RAM](#glossary-ram) changes and returns to the game [^1].

Consider a hypothetical "health stays at 100" cheat.
The ordinary cheat specifies the health address and replacement value.
The master code supplies the setup that gives the handler opportunities to perform that restoration.
The handler itself is part of the device's software; the master code need not contain an entire replacement program.
This example illustrates the distinction, rather than describing a particular game's code list.

---
### Does every game revision need a unique master code?
Each release needs a compatible master code, but a unique code for every variation is not an architectural requirement.
A revision can move the hook instruction or change the information used to recognize the game.
If the relevant details remain compatible, the setup may be reusable; a shared title alone does not establish that compatibility.

The Datel manual explicitly identifies different game versions as a possible explanation when correctly entered codes fail [^4].
Even a working master code does not prove that individual cheats match: the health variable or other target data may have moved independently.

Keep the game region and revision with the device family and master code.
When testing, enable one gameplay change at a time so its effect remains attributable.

---
### Do all GBA cheat cartridges use master codes?
The main code-based families covered here have master or enable mechanisms.
GBATEK documents game-identification and hook setup for CodeBreaker / Xploder as well as GameShark / Action Replay, with different formats for the different engines [^1].
Use the setup belonging to that engine and game release.

A preloaded game entry can already contain its master code.
Selecting cheats without typing an `(m)` line therefore does not establish that the device operates without one.
The Action Replay manual's permanently enabled `(m)` entry is an example of this [^4].

This does not mean every accessory carrying one of those brands uses a live cheat handler.
For example, the Xploder Action Reloader is a save-state product rather than the code-based Xploder Advance [^12].

---
## Why did other systems appear not to need master codes?
The need for a visible, game-specific setup code depends on how the device applies its changes.
A shared hook strategy can cover many games automatically, while direct hardware substitution can avoid a recurring software handler altogether.

### Nintendo 64 GameShark also had enablers
The [Nintendo 64](/n64) is not an exception to the existence of master codes.
[EnHacklopedia's N64 guide](https://doc.kodewerx.org/hacking_n64.html) explicitly documents enablers called "(M) Must Be On".
Their roles include choosing storage for active codes when a game uses the default location [^8].

The difference is that many N64 games can use a common installation strategy.
In his [GameShark Pro v3.30 reverse-engineering notes](https://forum.gamehacking.org/forum/video-game-hacking-and-development/research-development/10932-n64rd-v0-2-0), Parasyte describes a handler integrated into the system's exception path, with controller interrupts invoking the cheat engine before the game's normal handler continues [^7].
An exception handler is the CPU's entry point for events such as interrupts.
This provides recurring execution without requiring the user to supply an ordinary game-routine address for every title.

That default strategy has compatibility limits.
Parasyte documents later game-library differences that required additional master-code setup [^7].
The absence of a visible `(m)` entry for one game means the default setup suffices, rather than that the device has no hook.

The N64 GameShark's **Keycodes** are another term to keep separate.
The [original manual](https://www.emulation64.net/pdf/N64%20-%20Interact%20-%20GameShark%20%28Anglais%29.pdf) presents these as startup compatibility selections required by some games [^10].
They should not be treated as a direct equivalent of a GBA master code's recurring hook address.

---
### NES Game Genie used direct hardware substitution
The [NES](/nes) Game Genie offers a different explanation for the absence of a master code.
[NESdev's hardware description](https://www.nesdev.org/wiki/Game_Genie) explains how entered codes configure address, replacement and optional comparison values in the adapter.
During play, its hardware substitutes matching cartridge reads [^9].
That mechanism does not need a software routine to run periodically and rewrite working RAM.
The cheat still depends on the game's addresses and revision, but it does not need a GBA-style handler hook.

---
## Memory changes and saved games
A frozen value and a patched instruction can produce similar visible results through different paths.
In a hypothetical health system, repeatedly restoring health to 100 still allows the damage routine to execute.
Replacing the decrement instruction changes the routine itself.
Those approaches can differ when one hit causes death before the next restoration, or when damage also triggers animation and knockback.
This is an illustrative example, not a code for a particular commercial game.

Saving adds another distinction: temporary working state can become persistent progress.
Daniel Bloodworth's [February 2002 GameShark review](https://www.nintendoworldreport.com/review/3863/gameshark-for-game-boy-advance-game-boy-advance) documents PC save backup and restoration, and notes that saving after cheats can retain their changes.
His testing also found that combinations of codes could conflict or freeze a game [^5].

Back up the cartridge save before experimenting with inventory, completion flags or character data.
For an emulator experiment, keep a separate copy of the save file as well as any save state.

The later DUO product needs particular care in descriptions.
Its manual combines **Action Replay for GBA games** with **MAX Drive save management for DS games**.
It explicitly excludes DS and older Game Boy games from the Action Replay GBA mode; the two functions should not be collapsed into a claim that it cheats across all those systems [^4].

---
## Exercise - Turn a cheat address into a code lead
An emulator lets a researcher observe the memory relationship directly.
[mGBA's debugger features](https://mgba.io/2026/12/23/mgba-0.11.0/#more-stuff-for-developers) include watchpoints and memory-access logging, which can connect a changing value to the instructions that access it [^6].
Use a homebrew test program or a game image available to you for this exercise.

Start with one observable quantity, such as a counter, and narrow the candidates:

* **Find candidates** - Search for the displayed value, change it through normal play, then filter for the new value. Repeat with unchanged and changed states.
* **Check the representation** - Test the candidate's width and whether changing it affects game behavior. A matching display value may be a cached copy.
* **Trace a write** - Disable any freeze, set a write watchpoint on the candidate, and reproduce the event that changes it. Inspect the instruction and its callers.
* **Compare another event** - Repeat for replenishment, loading or a new level. This helps separate a general state update from one particular damage or reward path.

For example, finding the instruction that decrements a counter identifies a useful starting point for studying its owning object.
It does not by itself prove that every nearby byte belongs to that object, or that the same address survives a scene change.

An emulator can apply a memory change without reproducing the physical cartridge's bus substitution and execution path.
An emulator result therefore establishes the effect of the tested modification, while a claim about original hardware also needs evidence from that device.
Keep those observations separate in research notes.

The [GBA reverse-engineering hub](/gba) covers ARM and Thumb interpretation for following the instructions reached through a watchpoint.
For the wider hardware context, the cheat-device overview connects this approach with other cartridge and disc systems:

{% include_cached link-to-other-post.html post="/hardware/cheatcartridge" description="Cheat hardware across platforms, including Action Replay, Game Genie and the development of cartridge interception tools." %}

---
# References
[^1]: [GBATEK - GBA Cheat Devices and General Info](https://problemkaputt.de/gbatek.htm#gbacheatdevices), adapter operation, hooks and device families.
[^2]: [GameHacking.org - Hacking Game Boy Advance](https://wiki.gamehacking.org/Hacking_Game_Boy_Advance), GameShark Advance and Action Replay v3 descriptions.
[^3]: [Datel Reveals Action Replay for GBA](https://www.nintendoworldreport.com/pr/8504/datel-reveals-action-replay-for-gba), press release reproduced by Nintendo World Report, 9 April 2003.
[^4]: [Datel - Action Replay MAX GBA / MAX Drive DS instruction manual](https://uk.codejunkies.com/support_downloads/ARMAX_GBA_DS_English.pdf), sections 2.1.2, 2.1.4, 2.1.13 and 2.2.
[^5]: [Daniel Bloodworth - GameShark for Game Boy Advance review](https://www.nintendoworldreport.com/review/3863/gameshark-for-game-boy-advance-game-boy-advance), Nintendo World Report, 23 February 2002.
[^6]: [endrift - mGBA 0.11.0](https://mgba.io/2026/12/23/mgba-0.11.0/), debugger watchpoints and memory-access logging.
[^7]: [Parasyte - n64rd v0.2.0](https://forum.gamehacking.org/forum/video-game-hacking-and-development/research-development/10932-n64rd-v0-2-0), GameHacking.org, 10 August 2014. Reverse-engineering notes on GameShark Pro v3.30's exception handler and compatibility differences.
[^8]: [EnHacklopedia - Hacking Nintendo 64](https://doc.kodewerx.org/hacking_n64.html), "Enablers" section.
[^9]: [NESdev - Game Genie](https://www.nesdev.org/wiki/Game_Genie), hardware operation and configuration registers.
[^10]: [InterAct - Nintendo 64 GameShark manual](https://www.emulation64.net/pdf/N64%20-%20Interact%20-%20GameShark%20%28Anglais%29.pdf), "Using KeyCodes" section.
[^11]: [GameHacking.org - Action Replay for Game Boy Advance](https://wiki.gamehacking.org/Action_Replay_%28Gameboy_Advance%29), Datel attribution and relationship to GameShark.
[^12]: [GameHacking.org - Xploder](https://wiki.gamehacking.org/Xploder), Future Console Design and Fire International branding history; [Xploder for Game Boy Advance](https://wiki.gamehacking.org/Xploder_%28Game_Boy_Advance%29), developer-logo screenshots and distinction between Advance and Action Reloader.
[^13]: [GameVortex - Code Breaker GBA review](https://www.psillustrated.com/gamevortex/hard_rev.php/105), Pelican Accessories attribution and product description.
[^14]: [GameHacking.org - GameShark for Game Boy Advance](https://wiki.gamehacking.org/GameShark_%28Game_Boy_Advance%29), distinction between the early InterAct model and later Mad Catz models, including the loop-shaped cartridge.
[^15]: [GamingShed - HMV-branded Xploder Lite seller listing](https://www.ebay.co.uk/itm/377310471799), photograph of the HMV cartridge and packaging; platform listed as Nintendo Game Boy Color.
[^16]: [GAMEBOY-ADVANCE.net - Action Reloader Xploder review](https://www.gameboy-advance.net/accessories/action-reloader-xploder.htm), GBA capture / restore behavior and product photograph.
[^17]: [Best Buy - Datel Action Replay Ultimate Codes for use with Pokemon, DUS0210](https://www.bestbuy.com/site/datel-action-replay-ultimate-codes-for-use-with-pokemon/8177466.p?skuId=8177466), archived GBA product description and supported-game list.
