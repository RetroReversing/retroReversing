---
permalink: /intellivision
layout: post
category: intellivision
title: Intellivision Reverse Engineering
excerpt: Awesome list of Intellivision Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: Intellivision Reverse Engineering
    url: #
tags:
 - console
recommend:
 - console
 - introduction
 - devkit
recommendTitle: All Intellivision Posts
editlink: ../categories/consoles/Intellivision.md
updatedAt: '2026-12-03'
---

# Introduction
Mattel introduced the Intellivision in 1979. Its General Instruments CP1610 CPU, STIC video chip and mixed-width memory make it an unusual target if you are used to byte-oriented consoles [^1]. The resources here connect the machine's display model with accounts of how its games were built.

## How does the Intellivision build a screen?
The STIC draws the background from **BACKTAB**, a 20 by 12 grid of 240 entries in system RAM. Each entry selects an 8 by 8 graphics card and color information. The image data comes from fixed graphics ROM (GROM) or programmable graphics RAM (GRAM); moving objects use separate STIC registers [^1][^2]. A screen layout in a ROM can therefore be a table of card references rather than a linear bitmap.

The [Blue Sky Rangers' hardware account](https://www.zophar.net/fileuploads/2/10634exekb/intelli_tech.htm) is a good first stop for the CP1610, STIC, BACKTAB and graphics memory. Its examples explain why a programmer might reuse one card image in several colors. [John Sohl's 1981 BACKTAB grid](https://www.intellivision.us/intvlibrary/Intellivision_Book.pdf#page=78), reproduced in *Intellivision: How a Videogame System Battled Atari and Almost Bankrupted Barbie*, gives a contemporary address map for following those entries through code [^2].

## The Story of The Mattel Intellivision
[Newsmakers Games](https://www.youtube.com/watch?v=RhlDH46BzJ0) traces the console's development, including its General Instruments chipset, controllers and the ambitious Keyboard Component. It also discusses games such as *Utopia*, whose simulation design made use of the system in ways quite different from an arcade port.

<iframe width="560" height="315" src="https://www.youtube.com/embed/RhlDH46BzJ0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>

---
# Software Development for Intellivision
For the tools behind the cartridges, decle's [*Intellivision Development, Back-In-The-Day*](https://pub.intvprime.com/ba4ef/ie/References-Unsorted/Intellivision-Development-Back-in-the-Day-20200612.pdf) gathers contemporary documents and developer recollections. The author notes where memories are incomplete or contradictory and incorporates AtariAge discussion through June 2020 [^3].

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="Intellivision" %}

---
# References
[^1]: [Blue Sky Rangers, Intellivision hardware account](https://www.zophar.net/fileuploads/2/10634exekb/intelli_tech.htm).
[^2]: [*Intellivision: How a Videogame System Battled Atari and Almost Bankrupted Barbie*, section 2.7, reproducing John Sohl's 1981 BACKTAB guide](https://www.intellivision.us/intvlibrary/Intellivision_Book.pdf#page=78).
[^3]: [decle, *Intellivision Development, Back-In-The-Day*, June 2020](https://pub.intvprime.com/ba4ef/ie/References-Unsorted/Intellivision-Development-Back-in-the-Day-20200612.pdf).
