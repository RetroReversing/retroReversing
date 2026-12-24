---
layout: post
tags:
- gba
- middleware
title: GAX Sound Engine for Game Boy Advance
category:
- gba
- gameengines
placeholderimages:
- /public/images/gba/gax/gax-pipeline.webp
- /public/images/gba/gax/gax-version-chart.webp
permalink: /gax-sound-engine
breadcrumbs:
  - name: Home
    url: /
  - name: Game Engines & Middleware
    url: /games/engines
  - name: GAX Sound Engine
    url: #
recommend:
- gba
- middleware
editlink: /tools/middleware/GAX.md
excerpt: Shin'en's Game Boy Advance audio middleware, from its version strings to its ARM mixer and community decompilations.
updatedAt: '2026-12-24'
---

# Introduction
GAX is a commercial audio engine for the [Game Boy Advance](/gba), made by the German studio **Shin'en Multimedia**. It plays tracker-style music and sound effects, and it was an alternative to Nintendo's [M4A library](/game-boy-advance-sdk-m4a). The engine's copyright text credits its code to **B.Wodok** [^1].

Manfred Linzner and Bernhard Wodok founded Shin'en in 1999. The studio's first contract was the soundtrack for the Game Boy Color version of Tomb Raider, and it went on to supply audio middleware and music for handheld games [^2].

{% include article-figure.html src="/public/images/gba/gax/gax-pipeline.webp" alt="Flow diagram from song data in ROM through GAX_play, ARM routines and GAX_irq to the Direct Sound FIFOs" width="960" height="720" size="photo" caption="A simplified model of GAX playback, drawn for this article from the community decompilations." %}

---
# How did developers get GAX?
GAX was not sold as a separate library. Shin'en's [GAX Sound Engine page](https://www.shinen.com/music/music.php3?gax) says the studio only provided music composed for a project, bundled with the GAX player [^3]. Its music editor was proprietary. Shin'en could also import existing formats such as MOD and XM, or re-compose tracks without the original note data [^3].

A [June 2001 report from Nintendo World Report](https://nintendoworldreport.com/news/6081/gax-all-over-gba) relayed Shin'en's expectation that GAX would be in over two dozen games by the end of that year. The titles named there included Tony Hawk's Pro Skater 2, Spider-Man: Mysterio's Menace, Earthworm Jim and Shin'en's own Iridion 3D [^4].

## What could the engine do?
Shin'en's page advertises the following features. The CPU and RAM figures are the vendor's own, for a setup with 6 channels mixed at 16 kHz [^3].

Feature | Shin'en's description
---|---
Channels | Up to 32 for music and effects
Mixing rate | Up to 42 kHz
CPU use | 11% in the standard configuration
RAM use | 2 KB in the standard configuration
Song data | Run-length data decoded in real time
Sound generation | Wavetable and synthesis engines
Effects | 3-pass reverb and an adjustable low-pass filter
Speech | Real-time decompression, up to 60 minutes in 4 MB

The page also lists jingles, pause and resume, separate music and effect volumes, and multiplayer link support [^3].

---
# Which GAX version does a game use?
GAX leaves a readable version and date string in the ROM. This is the form found in version 2.01D [^1]:

```
GAX Sound Engine 2.01D (Sep 28 2001) (c) Shin'en Multimedia. Code: B.Wodok
```

The copyright symbol is stored as a single non-ASCII byte, shown here as `(c)`. A text search for `GAX Sound Engine` is therefore a quick first test on your own dumps:

```bash
strings -a game.gba | grep "GAX Sound Engine"
```

The open source tool [Gaxtapper](https://github.com/loveemu/gaxtapper) searches for the same prefix. Its `gaxtapper inspect -S *.gba` command prints the driver version for each ROM [^5].

---
## How did the versions change over time?
loveemu keeps a [list of games and their GAX version strings](https://gist.github.com/loveemu/f824847449f92587f575bfe466c470a1). The earliest entry is `v1.99d (Mar 13 2001)` and the latest is `3.05B (Sep 5 2006)`. Most entries use a 3.x release [^6].

{% include article-figure.html src="/public/images/gba/gax/gax-version-chart.webp" alt="Bar chart of GAX version families, with 3.05x the largest at 71 of 138 entries" width="960" height="720" size="photo" caption="Entries per version family, counted from [loveemu's list](https://gist.github.com/loveemu/f824847449f92587f575bfe466c470a1). The list is a community survey rather than a complete catalogue." %}

A version number alone does not identify a build. For example, the list has `2.01b` builds dated both Jun 8 and Jun 22 2001, and `2.11` appears with several dates [^6]. Some strings also carry suffixes such as `-NJ` or `-ND`. Record the whole string when comparing games.

The following table gives one example from several stages of the engine's life [^6]:

Game|Version string date|GAX version
---|---|---
Iridion 3D|Mar 13 2001|1.99d
Mortal Kombat Advance|Jun 22 2001|2.01b
Crash Bandicoot - The Huge Adventure|Sep 28 2001|2.01D
Tony Hawk's Pro Skater 3|Dec 20 2001|2.11
Iridion II|Mar 5 2003|3.03A
Crash Nitro Kart|Aug 13 2003|3.05
Sigma Star Saga|Aug 16 2004|3.05A
Happy Feet|Sep 5 2006|3.05B

---
# How is GAX music stored?
loveemu's [GAX research note](https://gist.github.com/loveemu/9b3063ffd9a76cb18e379324e43f3251) describes the data layout. It is based mainly on version 3, and details differ between releases [^7].

A song header gives the channel count, rows per pattern, pattern count, loop point, volume and mixing rates. It also points to the pattern data, instruments and samples [^7]. Each channel has its own list of patterns, and every list entry can transpose its pattern by a number of semitones [^7].

Sound effects and other shared samples use a song header with zero channels [^7]. Version 2 uses a different arrangement, in which a song is a set of "handlers" made of function pointers and their data [^7].

The research note lists these mixing rates in Hz [^7]:

```
5735, 9079, 10513, 11469, 13380, 15769, 18158, 21025, 26760, 31537, 36316, 40138, 42049
```

## Song titles and composers
Songs can carry a text string with their title and composer, in the form `"Title" (c) Composer`. The research note found no code that references it [^7]. This makes the strings useful for naming tracks and for finding where the music data sits.

GAX has no central song list like the one in Nintendo's M4A (also called MusicPlayer2000). Gaxtapper builds its list of songs by pattern-scanning the whole ROM [^5].

---
# How does a game call GAX?
The names below come from community decompilations, not from a public SDK. Shin'en did not sell one [^3], and older tools use their own nominal names [^7]. The [2.01D decompilation](https://github.com/Almamu/CrashBandicootXS-decomp/tree/273429229394b5aeeae1ddc61348f41aeac5b001/lib/gax) and the [3.05A decompilation](https://github.com/beanieaxolotl/shinen-gax-decomp) include these functions [^1] [^8]:

Function|Job
---|---
`GAX2_new`|Fill a parameter block with defaults
`GAX2_init`|Set up the engine with a song and a block of work memory
`GAX_irq`|Service sound DMA from the vertical blank interrupt
`GAX_play`|Mix the next frame of audio
`GAX2_jingle`|Start a jingle
`GAX_fx`|Play a sound effect
`GAX_set_music_volume`|Change music volume
`GAX_pause` and `GAX_resume`|Pause and resume playback

The game supplies the work memory. Its required size depends on the song and settings, and it can live in internal or external RAM [^5] [^7].

---
# What does reverse engineering show?
## ARM code copied into work RAM
Most of GAX is Thumb C code. The heavy inner loops are hand-written ARM routines for resampling, filtering, echo and downmixing. The engine copies them into its work RAM and runs them from there [^9].

The C code enters these routines through a few instructions of inline assembly. Another short inline sequence waits while the sound DMA channels are reset [^1] [^9]. The [Game Boy Advance page](/gba) explains why games move busy code out of cartridge ROM.

The matching 2.01D project builds the C parts with `agbcc` at `-O2` with Thumb interworking [^9]. See the [GBA compilers reference](/gba-compilers) for how that compiler differs from others.

## A check on the version text
The 2.01D initialisation code reads the first three letters of the version string. If they are no longer `GAX`, it changes the reload value of the timer that paces the samples [^10]. Anyone editing a ROM should leave the string alone. The check looks like a guard against removing the credit, although the source does not state its purpose.

## A built-in error screen
GAX includes its own fatal error screen with a small font. It halts the game and prints the name of the failing function with a message [^11]. In version 3.05A the messages cover cases such as running out of memory or passing a null parameter block [^8].

---
# Tools and decompilation projects
The following public projects are useful starting points:
* **[Gaxtapper](https://github.com/loveemu/gaxtapper)** - Makes GSF music files from GAX games. Its README says most 3.x titles work, 2.x support is not yet stable, sound effects cannot be extracted and most Vicarious Visions games are unsupported [^5].
* **[GaXM](https://github.com/byvar/gaxm)** - An experimental converter from GAX data to XM modules. Its README explains effects that XM cannot reproduce, including GAX's instrument patterns [^12].
* **[shinen-gax-decomp](https://github.com/beanieaxolotl/shinen-gax-decomp)** - A work-in-progress decompilation targeting version 3.05A [^8]. The repository did not state a licence when checked in December 2026.
* **[CrashBandicootXS-decomp](https://github.com/Almamu/CrashBandicootXS-decomp)** - A matching decompilation of a Crash Bandicoot game that includes version 2.01D as a library. The project code is GPL-3.0, while its libraries keep their authors' terms [^13].

---
# Related Shin'en audio engines
Shin'en's handheld audio middleware also includes **GHX**, **DSX** and **NAX**, with NAX based on GAX [^14].

---
# References
[^1]: [Almamu, CrashBandicootXS-decomp, GAX data tables and internal header](https://github.com/Almamu/CrashBandicootXS-decomp/tree/273429229394b5aeeae1ddc61348f41aeac5b001/lib/gax)
[^2]: [MCV/Develop, "Shin'en", 17 September 2007](https://mcvuk.com/development-news/shinen/)
[^3]: [Shin'en Multimedia, The GAX Sound Engine](https://www.shinen.com/music/music.php3?gax)
[^4]: [Nintendo World Report, "GAX all over GBA", 11 June 2001](https://nintendoworldreport.com/news/6081/gax-all-over-gba)
[^5]: [loveemu, Gaxtapper README and source](https://github.com/loveemu/gaxtapper)
[^6]: [loveemu, List of games using the GAX audio engine](https://gist.github.com/loveemu/f824847449f92587f575bfe466c470a1)
[^7]: [loveemu, Research Note - Shin'en GAX Sound Engine (GBA)](https://gist.github.com/loveemu/9b3063ffd9a76cb18e379324e43f3251)
[^8]: [beanieaxolotl, shinen-gax-decomp, commit 747dd8e](https://github.com/beanieaxolotl/shinen-gax-decomp/tree/747dd8ec979fd9c1ea92756bc33f9ffe32d41ce3)
[^9]: [CrashBandicootXS-decomp, GAX implementation notes](https://github.com/Almamu/CrashBandicootXS-decomp/blob/273429229394b5aeeae1ddc61348f41aeac5b001/docs/libraries.md#gax-implementation-notes)
[^10]: [CrashBandicootXS-decomp, gax_playstart.c](https://github.com/Almamu/CrashBandicootXS-decomp/blob/273429229394b5aeeae1ddc61348f41aeac5b001/lib/gax/src/gax_playstart.c)
[^11]: [CrashBandicootXS-decomp, gax_fatal_error.c](https://github.com/Almamu/CrashBandicootXS-decomp/blob/273429229394b5aeeae1ddc61348f41aeac5b001/lib/gax/src/gax_fatal_error.c)
[^12]: [byvar, GaXM README](https://github.com/byvar/gaxm)
[^13]: [CrashBandicootXS-decomp README](https://github.com/Almamu/CrashBandicootXS-decomp/blob/273429229394b5aeeae1ddc61348f41aeac5b001/README.md)
[^14]: [Wikipedia, Shin'en Multimedia](https://en.wikipedia.org/wiki/Shin%27en)
