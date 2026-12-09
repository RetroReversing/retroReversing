---
permalink: /ps1
layout: post
category: 'ps1'
title: 'Sony PlayStation 1 (PSX)'
placeholderimages:
- /public/consoles/Sony Playstation.webp
- /public/images/ps1/playstation-development-kit.webp
recommend: ps1
recommendTitle: All PS1 Posts
excerpt: Awesome list of Sony PlayStation 1 Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: Sony PlayStation 1
    url: #
redirect_from:
 - /playStation-architecture
 - /ps1-gte
 - /Evolution-of-Playstation-Games
 - /inside-playstation
 - /ps1/
 - /ps1-radare2
videocarousel:
  - title: Video 1
    image: https://img.youtube.com/vi/MPXpH2hxuNc/hqdefault.jpg
    youtube: 'MPXpH2hxuNc'
  - title: Video 2
    image: https://img.youtube.com/vi/JqeFT67U-xo/hqdefault.jpg
    youtube: 'JqeFT67U-xo'
  - title: Video 3
    image: https://img.youtube.com/vi/hT5NSWS-znc/hqdefault.jpg
    youtube: 'hT5NSWS-znc'
editlink: ../categories/consoles/PS1.md
updatedAt: '2026-12-05'
tags:
  - ps1
---

# Introduction to Hacking the Sony PlayStation
Sony's first PlayStation stores game data on CD-ROM and runs MIPS code alongside dedicated geometry, graphics, and sound hardware. That division of work makes a disc image, an executable, and a frame of 3D graphics three different starting points for reverse engineering. This hub connects them to development tools and game-specific research. The console could look modest beside the Nintendo 64 and Sega Saturn on paper, yet its best games could be just as visually striking.

---
## Games
The game pages below show what survives beyond a retail disc: debug symbols, developer accounts, and reconstructed code.

### PlayStation 1 Games with Debug Symbols
An excellent way to start reverse engineering is to find games where the developers accidentally left the `Debug symbols` in the retail release of the game. While this is not very common it has happened for a few games released for the PlayStation One and gives you access to all the original function and variables names that were used in the retail source code.

{% include_cached link-to-other-post.html post="/ps1-debug-symbols" description="For a list of PS1 games that have debug symbols available check out this post." %}

### Crash Bandicoot
Crash Bandicoot was one of the first 3d platformers that managed to deliver quality gameplay while looking impressive for its time. 

It was created by Andy Gavin and Jason Rubin for release on the original PlayStation console, and both developers have been kind enough to share ample amount of information on how the game was implemented.

{% include_cached link-to-other-post.html post="/crash-bandicoot" description="To find out how Crash Bandicoot was developed check out this post." %}

### Evolution of (Playstation) PS1 Games 1995-2018
GameForest presents a comprehensive visual timeline of the PlayStation platform's library, showcasing the graphical and gameplay evolution from 1995 to 2018. 
The compilation chronicles major releases across the console generations, starting with early PS1 titles like Jumping Flash! and Arc the Lad, moving through the PS2 and PS3 eras with defining games such as Grand Theft Auto and Uncharted, and concluding with modern PS4 blockbusters like Horizon Zero Dawn and God of War.
<iframe width="560" height="315" src="https://www.youtube.com/embed/JMzopZ2dK18" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### PS1 Exclusives
The most valuable reverse engineering projects tend to be the **platform exclusives** that have never been re-released as these are the games that can benefit the most from enhancements on modern hardware.

Wikipedia maintains a list of PlayStation 1 exclusives - [PlayStation (console)-only games - Wikipedia](https://en.wikipedia.org/wiki/Category:PlayStation_(console)-only_games)

### Remastered PS1 Games
Some classic PS1 games have been remastered or remade for more modern consoles, if you are looking to reverse engineer one of these games it may help to look at the modern version to find additional information that may be relevant.

Name | Platform | Notes
---|---|---
Ape Escape | PSP | Source Code was ported to the PSP as **Ape Escape: On the Loose**
Crash Bandicoot 1-3 | PS4, Switch, PC, XboxOne | Remade in Alchemy engine but tried to be as faithful as possible to the originals
Crash Team Racing | PS4, Switch, XboxOne | Remade in Alchemy Engine with additional content from Crash Nitro Kart and Crash Tag Team Racing
Castlevania SOTN | Xbox360, PS4, iOS, Android | Re-Released in Castlevania Requiem compilation
Final Fantasy 7-9 | PS4, Switch | 
Legend of Mana | PS4, Switch, iOS, Android | Original engine but with higher resolution assets? (confirmation required)
MediEvil | PS4 | Remade in the Unreal Engine
Mega Man X 4 | PS4, Switch, XboxOne | Source Code Port of X4 Released in **Mega Man X Legacy Collection**
Metal Gear Solid | Gamecube | Remade for Gamecube as **Metal Gear Solid: The Twin Snakes**
PaRappa The Rapper | PSP, PS4 | The PS4 version is actually just a the PSP version emulated with higher resolution assets
Resident Evil 1-3 | PS3, PS4, XboxOne | Does this use original engine with higher resolution assets?
SaGa Frontier | PS4, Switch, iOS, Android, Windows | 
Spyro 1-3 | PS4, Switch | Remade in Unreal Engine 4 but aims to be as faithful as possible to the originals
Tony Hawk's Pro Skater 1+2 | PS4/5, Switch, XboxOne | Remade in Unreal Engine 4

Wipeout Omega Collection is one game that did not make the list as its technically not a remaster of the PS1 original.
This list also doesn't include projects such as **PS one Classics** as they were just emulations of the original PS1 games running on a more modern console and not either a source port or a full remake.

---
### Dino Crisis Modern Edition
Rotmill's [Dino Crisis Modern Edition](https://github.com/Rotmill/Dino-Crisis-Modern-Edition) is a fan mod that rebuilds the PS1 game from the user's own disc image into a native Windows program.
It adds an over-the-shoulder camera, updated controls and quality-of-life settings. The project's setup translates game code to C using the psxrecomp framework and builds it locally; this is not a claim that a matching decompilation has been completed [^7].

The repository and installer contain no original game files. See the project's supported-disc list before attempting a build, and do not redistribute the generated game program [^7].

---
## Tool-Assisted-Speedruns (TAS) for PS1
In this video EZScape demonstrates a few speed runs for PS1 games that could never be possible by humans as they require changing the controller input every single frame. He shows techniques such as Zig-zagging in Crash Bandicoot, Pac-Man World and Spyro 3.
<iframe width="560" height="315" src="https://www.youtube.com/embed/ZchqpHU_Hfk" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

If you are interested in creating your own Tool-Assisted-Speedruns then you might want to check the latest version of **BizHawk**. If you are interested in improving some existing TAS then check out [PS1 Tool-assisted movies - TASVideos](https://tasvideos.org/Movies-PSX)

## Homebrew

### PSXSplash Documentation: Unity to PS1 Homebrew
The [PSXSplash](https://psxsplash.github.io/docs/latest/) documentation provides a comprehensive guide for using SplashEdit, a Unity editor package designed for building PlayStation 1 games. This toolchain allows developers to design scenes in Unity, write game logic using Lua, and export the project directly to real PS1 hardware or emulators. The documentation covers essential technical topics such as VRAM packing, texture quantization, MIPS compiler integration, and Lua API references for handling entities, audio, and animations.

{% include link-to-other-site.html url="https://psxsplash.github.io/docs/latest/" description="The PSXSplash documentation offers a detailed technical walkthrough for using Unity as a front-end editor to create authentic homebrew for the original PlayStation." image="https://opengraph.githubassets.com/1/psxsplash/splashedit" title="Introduction - PSXSplash Documentation" %}

---
# Hardware

---
## Disc protection and modchips
[Technology Connections](https://www.youtube.com/watch?v=XUwSOfQ1D3c) explains the PlayStation's disc copy protection and its limitations. It provides background for understanding how modchips interact with the authentication process.

<iframe width="560" height="315" src="https://www.youtube.com/embed/XUwSOfQ1D3c" title="Sony&#x27;s Clever but Flawed PlayStation Copy Protection--And How They Might Have Fixed It" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

[MattKC](https://www.youtube.com/watch?v=INxyKrcYNoE) demonstrates making a PlayStation modchip from scratch. The project gives a hardware implementation example alongside the security explanations.

<iframe width="560" height="315" src="https://www.youtube.com/embed/INxyKrcYNoE" title="Making a PlayStation 1 modchip from SCRATCH" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

[Modern Vintage Gamer](https://www.youtube.com/watch?v=7HOBQ7HifLE) explains how the PlayStation's security was defeated. It supplies a broader account of the protection system alongside the modchip construction example.

<iframe width="560" height="315" src="https://www.youtube.com/embed/7HOBQ7HifLE" title="How the Sony PlayStation PS1 Security was defeated | MVG" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

## Retail PlayStation hardware
The motherboard separates program execution, polygon drawing, CD access, and audio into distinct components. The main parts are:
* 32-bit MIPS CPU (33.96Mhz)
* GPU - Unlike more modern GPUs it Only handled 2D Polygons (360k per second) [^1]
* Geometry Transformation Engine (GTE) - 1.5M Vertices per second [^1]
* 24 Channel sound chip (SPU)


### Main Board
<section class="postSection">
    <img src="/public/magazine/Playstation1_Motherboard.jpg" class="wow slideInLeft postImage" style="padding-right:15px" />
<div markdown="1">
  1. The CPU (MIPS R3000A 33.96Mhz 32-bit [^4])
  2. ROM containing the Operating System (512KB [^4])
  3. The GPU
  4. Main RAM (DRAM)
  5. Video RAM (VRAM)
  6. Sound Processing Unit (SPU)
  7. Sound RAM (512K)
  8. CD Controller
  9. CD DSP (Digital Signal Processor)
  10. Digital Audio Converter
  11. ???
  12. Video de/encoder
</div>
</section>

### The CPU
If you thought that the Nintendo 64 was the only console that partnered with SGI for this generation of consoles you would be mistaken, the CPU for the original PlayStation used technology licensed from SGI and build by `LSI Logic Corp` [^5].

The CPU used for the PlayStation was not just a simple MIPS  R3000A, it was partnered with additional `co-processors` to handle system resources and geometry processing. There was actually only 2 co-processors in the CPU named COP0 and COP2 as COP1 and COP3 were not present in the chip.

### System Control Co-processor (COP0)
The System control co-processor was the part of the CPU that handled memory management, interrupts and hardware breakpoints. This allows the main processor to focus on game logic while the system co-processor handled all the lower-level details [^6].


### Geometry Transformation Engine (GTE)
The Geometry Transformation Engine (GTE) was what allowed the PlayStation to handle 3D graphics, it was specifically designed to do the sort of fast mathematical calculations used for Vertex/Geometry processing. Without it the PlayStation hardware would not have been able to pull of the excellent 3D graphics it was known for in its time.

The GTE is the second co-processor attached to the main processor of the PS1 and this it is also reffered to as Cop2.

It is ideal for the mathematics required to do calculations in 3D space, as it is much faster than the main cpu for these sort of calculations.

Some of the main uses for the GTE are:
* 3D Rotation/Translation/Projection calculations
* Fogging calculations
* Lighting calculations
* Colour calculations

The PSY-Q development environment exposes the gte functionality to programmers using a bunch of functions and assembly instructions that start with gte_, for example gte_ncdt().


One interesting limitation of the PS1 GPU is that it didn't have a Z-buffer so polygons needed to be sorted by the PS1 CPU instead, so often the Painters algorithm was used [^3].

---
#### Why PlayStation graphics wobble
[Modern Vintage Gamer](https://www.youtube.com/watch?v=x8TO-nrUtSI) explains the warping and wobble associated with PlayStation graphics. The visual examples help connect the console's rendering limitations with their appearance in games.

<iframe width="560" height="315" src="https://www.youtube.com/embed/x8TO-nrUtSI" title="Why PlayStation 1 Graphics Warped and Wobbled so much | MVG" loading="lazy" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen style="max-width:100%;height:auto;aspect-ratio:16/9;"></iframe>

---
## Development Kit Hardware
Development kits are released to game developers before the launch of the system to allow games to be developed for the system's launch. These systems would evolve over the systems lifespan and contained useful features for debugging and optimizing games for the platform. These systems were not just limited to the official offerings by Sony as a few other publishers had their own versions of development hardware.

### Official Development Kit
The official development kit for the PS1 was a partnership between Sony and SN Systems which allowed developers to use their PC to interact with the real PS1 hardware.

{% include_cached link-to-other-post.html post="/official-playStation-devkit" description="For more information on the official Sony PlayStation Devkit check out this post." %}

### Official Consumer Development Kit (Net Yaroze)
The official development kit for the PS1 was only available for licensed game developers but there was a stripped-down version available for the general public known as Net Yaroze.

{% include_cached link-to-other-post.html post="/net-yaroze" description="For more information on the consumer development kit known as Net Yaroze check out this post." %}

---
## Unofficial Hardware Add-ons

### Sony PlayStation VCD Player Add-On Card
The YouTuber **Scarlet Sprites** has a good overview of this rather rare unofficial Chinese PS1 add-on which allowed playing the rather obscure Video CD (VCD) format on retail PlayStation 1 consoles:
<iframe width="560" height="315" src="https://www.youtube.com/embed/gcdxsV0Qo0s" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
It plugged into the back of the console via the IO and AV ports without any need for additional power and has a switch on the top to switch between VCD mode and game mode. This suggests that the PlayStation first boots into the IO port before running the game disc.

Also note that there was an official PS1 model released in Japan that played Video CDs called the **SCPH-5903 VideoCD** which has additional hardware inside the console.

---
# Software Development Kits

## Official Software development kit
The Official Software development kit was developed by a partnership between **SN Systems** who are known for excellent 3rd party development kits and the Game Studio **Psygnosis** who are known for excellent quality games. 

It was initially called **PSY-Q** and even although it was owned by Sony it was actually a cross-platform development kit which included support for the Sega Saturn!

Sony later rebranded the SDK to **SDevTC** at some point in 1998(?).

{% include_cached link-to-other-post.html post="/Official-PlayStation-1-Software-Development-Kit" description="For more information on Official SDK for the PlayStation 1 check out this post." %}

## Official 3D Graphics Tools (DTL-S220A)
In August 1998 Sony provided a CD to developers with a bunch of 3D Graphics tools[^2] such as:
* **Meditor** - Material Editor
* BMP2TIM, PICT2TIM, RGB2TIM, TIMUTIL.EXE - Tools to convert image formats into the PS1 texture image format TIM

Also provided was the **3D Graphics Tools manual** with tutorials on how to use the provided software.

## PS1 File formats
{% include_cached link-to-other-post.html post="/ps1-file-formats" description="For more information on PS1 File Formats check out this post." %}

---
## What happens when a PlayStation boots?
The BIOS prepares the hardware, draws the startup screens, and decides whether to start a game or keep the built-in menu running.

{% include_cached link-to-other-post.html post="/ps1-bios" description="Follow the PlayStation BIOS from the first instruction in ROM through the startup chime, system menu, and handoff to a game." %}

---
## PS1 Executable Format
### How does a PlayStation disc name its boot program?
Sony's [PlayStation Developers Guide](https://psx.arthus.net/sdk/Psy-Q/DOCS/TECHNOTE/scee_dev.pdf) instructs publishers to place `SYSTEM.CNF;1` at the root of the disc. Its `BOOT` line gives the path of the executable to load. For a disc with product code `SLUS-12345`, the prescribed filename is `SLUS_123.45;1`; the underscore and period are part of the filename convention [^8].

```ini
BOOT = cdrom:\SLUS_123.45;1
TCB = 4
EVENT = 10
STACK = 801fff00
```

The boot file is a `PS-X EXE`, whose 0x800-byte header records its initial program counter, RAM destination, and code size. The [PSX-SPX executable reference](https://psx-spx.consoledev.net/dev/ps1/cdr/cdromfileformats/executables/) maps those fields. Check `SYSTEM.CNF` first when locating a game's entry point; a disc can also contain other executables and data files [^9].

The PS1-EXE page goes deeper into the file format:
{% include_cached link-to-other-post.html post="/ps1-exe" description="Read the PS-X EXE header and identify where the program loads in RAM." %}

---
## PS1 Emulation

### bleem! Commerical PS1 Emulator for Pentium 166+ PCs
[Zophar](https://www.youtube.com/watch?v=RCw6LpHx9wM&t=3453s) has released an in-depth interview with veteran programmer Randy Linden, diving into his extensive career in reverse engineering and emulator development. The video covers the technical hurdles of creating the bleem! PlayStation emulator for the PC, including the implementation of a dynamic optimizing recompiler to achieve playable speeds on a Pentium 166. Additionally, it details his groundbreaking work reverse engineering hardware to port Doom to the Super Nintendo using the Super FX chip.

<iframe width="560" height="315" src="https://www.youtube.com/embed/RCw6LpHx9wM" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

---
# Game Asset Creation Tools
Ever wondered how your favourite game artists made assets for PlayStation 1? Although the exact software used for most games are still a secret, we have managed to piece together what we know so far about how 3D models and 2D Images were created.

## What software was used to create 3D models for PS1 games?
To create 3D models for PlayStation 1 games the following tools are known to have been used:
* **trueSpace for PlayStation** - Directly reads the PS1 RSD format rather than going through the standard DXF [^2]
* **3D Studio** - Exports to DXF format
* **AutoCAD** - Exports to DXF format but not really made for game development

## What software was used to create 2D Textures and Sprites for PS1 games?
To create textures (and therefore sprites) the following tools are known to have been used:
* **Adobe Photoshop** - A plugin was available to directly edit PlayStation TIM files without requiring conversion [^2].

---
# Reverse Engineering PS1 Games

## AI Assisted Matching Decompilation
Start with your own disc image in decompdecomp, let local tools collect free matches, then connect a coding agent. Our Chicken Run walkthrough explains PS1 compiler detection, overlays and how to read the function map.

{% include_cached link-to-other-post.html post="/ai-assisted-ps1-decompilation" description="Start a PS1 matching decompilation in the app, using Chicken Run as the worked example." %}

---
## Radare2
Start with the `BOOT` path in `SYSTEM.CNF` to locate the executable on the disc image. For example, a European release might name `SLES_032.85`.

Then open it with radare2 like so:
```bash
r2 ./SLES_032.85
```

### Fix the PS1 Offset in r2
To Disassemble PS1 Binary files (MIPS little endian) you need to map a file at offset 0x80010000 like so:
```
o ./SLES_032.85 0x80010000 rwx
```
Replace SLES_032.85 with the location of your own PSX executable.

Now we want to analyze all the functions in the executable like so:
```
aaaa
```

---
# All Posts
<div>
{% include console.html %}
</div>

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platforms="PlayStation|Sony PlayStation" %}

---
# References
[^1]: [20 Years of PlayStation®. Console development past and future - Unite Europe 2015 - YouTube](https://www.youtube.com/watch?v=fwCVTqSmioI)
[^2]: 3D Graphics Tools manual from August 1998
[^3]: Edge Magazine issue 20 (May 1995)
[^4]: [What's inside a Playstation? - YouTube](https://www.youtube.com/watch?v=JqeFT67U-xo&feature=player_embedded)
[^5]: [PlayStation technical specifications - Wikipedia](https://en.wikipedia.org/wiki/PlayStation_technical_specifications#Central_processing_unit_(CPU))
[^6]: [ www.raphnet.net/electronique/psx_adaptor/Playstation.txt](http://www.raphnet.net/electronique/psx_adaptor/Playstation.txt)
[^7]: [Rotmill, Dino Crisis Modern Edition README](https://github.com/Rotmill/Dino-Crisis-Modern-Edition), features, build process and disc requirements, consulted 24 October 2026.
[^8]: [Sony Computer Entertainment Europe, PlayStation Developers Guide, section 5.5.1b](https://psx.arthus.net/sdk/Psy-Q/DOCS/TECHNOTE/scee_dev.pdf).
[^9]: [PSX-SPX, CD-ROM PlayStation EXE and SYSTEM.CNF](https://psx-spx.consoledev.net/dev/ps1/cdr/cdromfileformats/executables/).
