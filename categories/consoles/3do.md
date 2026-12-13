---
permalink: /3do
redirect_from:
  - /3do/
layout: post
title: 3DO Interactive Multiplayer
recommend: 3do
recommendTitle: All 3DO Posts
editlink: ../categories/consoles/3do.md
category: 3do
excerpt: Awesome list of 3DO Game Development and Reverse Engineering information
breadcrumbs:
  - name: Home
    url: /
  - name: Consoles
    url: /consoles
  - name: 3DO Interactive Multiplayer
    url: #
tags:
  - 3do
updatedAt: '2026-11-29'
---

# Introduction
The 3DO Interactive Multiplayer was a console standard developed by Trip Hawkins' 3DO Company and licensed to hardware makers. That distinction matters when examining a game: the same disc could run on substantially different 3DO players because the Portfolio operating system provided a common software interface [^2]. This page gathers the original development documents and practical hardware references behind that interface.

## What hardware did a 3DO game run on?
The Panasonic FZ-1 technical guide describes an ARM60 CPU running at 12.5 MHz alongside the MADAM and CLIO system chips. Its 3 MB of main memory includes DRAM and dual-port video RAM; only the latter can serve as a frame buffer [^3]. This is a useful starting point when a disassembly's CPU work seems modest but a scene still strains the machine: the video hardware and shared memory bus have their own limits.

The [Panasonic FZ-1 Technical Guide](https://3dodev.com/_media/documentation/manuals/panasonic_fz-1_-_technical_guide_us.pdf) gives board-level diagrams and describes how MADAM arbitrates access to memory. For software behavior across player models, use the [original Portfolio 2.5 and Toolkit 1.5 documentation](https://www.3dodev.com/documentation/development_documents) instead [^2].

---
# Development Hardware
*Game Developer* described a development setup costing about $15,000, including its Macintosh Quadra, and noted that it supplied material from Time Warner's film library [^1]. That contemporary account captures the pitch, but the surviving manuals are more useful for reconstructing the actual workflow.

## What did a development workstation need?
The [3DO CD mastering requirements](https://ext.3dodev.com/3DO/Portfolio_2.5/OnLineDoc/DevDocs/ppgfldr/smmfldr/cdmfldr/01CDM001.html) specify a 68040 Macintosh or a suitable PowerPC Macintosh, Macintosh Programmer's Workshop, Portfolio and Toolkit software, and 3DO development hardware. One supported arrangement used a NuBus card connected to a 3DO Station; another used a development card in the Mac and an external 3DO CD-ROM drive for testing [^4]. A Quadra was therefore one possible host, not a requirement of every setup.

## Where are the original SDK examples?
The [3DO Development Repo's document index](https://www.3dodev.com/documentation/development_documents) links the Portfolio 2.5 manuals, original example programs and header files. The community [3DO DevKit](https://github.com/trapexit/3do-devkit) also keeps original SDK examples alongside reworked versions; its maintainers warn that the originals need extra effort to build [^5]. Compare an example's calls with the Portfolio manual before assuming a modern DevKit wrapper appeared in a retail-era project.

---
# Magazine Interviews
The magazine index collects developer interviews tagged for this system across all indexed magazines.

{% include interview-table.html platform="3DO" %}

---
# References
[^1]: Game Developer Magazine issue 1
[^2]: [3DO, "Programming in the 3DO Environment," Portfolio 2.5 documentation](https://3dodev.com/documentation/development/opera/pf25/ppgfldr/smmfldr/gspfldr/programming_in_the_3do_environment).
[^3]: [Panasonic and The 3DO Company, *FZ-1 Technical Guide*, section 3-1](https://3dodev.com/_media/documentation/manuals/panasonic_fz-1_-_technical_guide_us.pdf).
[^4]: [3DO, "Requirements for a 3DO Development System," Portfolio 2.5 documentation](https://ext.3dodev.com/3DO/Portfolio_2.5/OnLineDoc/DevDocs/ppgfldr/smmfldr/cdmfldr/01CDM001.html).
[^5]: [trapexit, 3DO DevKit README, documentation and examples](https://github.com/trapexit/3do-devkit/blob/master/README.md).

