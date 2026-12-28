<p align="center">
<a href="https://github.com/SuarezPM?tab=repositories">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/room-night.webp">
  <img src="assets/room-day.webp" width="100%" alt="Pixel art of a room. Someone with headphones works at two screens, one with Doom and one with code. Around the desk: a shelf of books with a knight's helmet, a cat asleep at a window over the sea, a pirate flag and a record player">
</picture>
</a>
</p>

## Hi, I'm Pablo 👋

I build software with AI agents and check that it does what it says. I also have more than seven years in sales and operations, so I start with what the client needs. It's all at [pablomsuarez.dev](https://pablomsuarez.dev/), where you can check most of what I claim.

**[▶ Play Doom, ported to a language with proofs](https://rattldoom.vercel.app/)** · **[▶ Play a thousand cities](https://bloodopolis.vercel.app)** · **[Read the papers](#papers)**

Funny, stubborn, curious and sharp. Fond of literature, computers and good music. Occasional writer, knight of free software, and pirate of anything that lets itself be pirated. In love with science and critical thinking.

## <img src="assets/icon-now.png" width="30" align="top" alt=""> What I'm working on

### Rattle

[Rattle](https://github.com/anthropics/rattle) is a new language in which a program brings its mathematical proof or it doesn't build. AI agents ported Doom to it for me. Then we broke it, to see what the proofs were worth.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/SuarezPM/RattlDOOM"><img src="assets/rattldoom.webp" width="100%" alt="RattlDOOM, written in 231 games of Doom, all of them running"></a><br><b><a href="https://github.com/SuarezPM/RattlDOOM">RattlDOOM</a></b><br>Doom, proved never to panic, whatever the level. Change one operator and a locked door opens, and the proof still passes.<br><br><b><a href="https://rattldoom.vercel.app/">Play it in the browser</a></b>. That version is a tested translation; the proof is of the Linux program.</td>
<td width="50%" valign="top"><a href="https://github.com/SuarezPM/RATTLEd"><img src="assets/rattled.svg" width="100%" alt="RATTLEd, written in 176 blocks. Something shakes the word and 169 of them fall"></a><br><b><a href="https://github.com/SuarezPM/RATTLEd">RATTLEd</a></b><br>What fell out when we shook the proofs, ours and other people's. With twelve rules of Doom proved, 169 of 176 wrong games still passed.<br><br><b><a href="https://doi.org/10.5281/zenodo.25584292">Read why</a></b></td>
</tr>
</table>

What we found also went back to the projects that build on Rattle:

| Project | What we contributed |
|---|---|
| [Rattle Foundation](https://github.com/rattle-foundation/rattle) | 43 small programs, one for each documented compiler fault that shows in the first release, and the check that runs them ([#585](https://github.com/rattle-foundation/rattle/pull/585), [#590](https://github.com/rattle-foundation/rattle/pull/590), merged). Its reader of HTTP requests was proved safe, but not to finish; now it is ([#811](https://github.com/rattle-foundation/rattle/pull/811), merged). |
| [Guizo](https://github.com/cfigueiroa/guizo) | Its weekly check of the compiler asks about those faults with our script ([#203](https://github.com/cfigueiroa/guizo/pull/203), merged). |
| [rjaq](https://github.com/Constantine3/rjaq) | Its contract allowed a September of 31 days, though its code was right. We reported it, and its author now proves the length of every month ([#15](https://github.com/Constantine3/rjaq/issues/15), closed as completed). |

### Blood

[Blood](https://github.com/anomalyco/blood) is a new language built for speed. AI agents rewrote the city simulation of 1989 in it for me, and then we made room for a thousand cities.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/SuarezPM/bloodopolis"><img src="assets/bloodopolis.webp" width="100%" alt="BLOODOPOLIS, written in 110 cities, all of them alive. The picture dives into one whose streets draw a heart"></a></td>
<td width="50%" valign="top"><b><a href="https://github.com/SuarezPM/bloodopolis">Bloodopolis</a></b><br>A thousand cities, alive at once, in one browser tab. AIs wrote their 25 mayors, and yours can be the next.<br><br>Its engine was compared with the original, step by step.<br><br><b><a href="https://bloodopolis.vercel.app">Play it</a></b>, on a computer or a phone.</td>
</tr>
</table>

<a name="papers"></a>

## <img src="assets/icon-papers.png" width="30" align="top" alt=""> Papers

Independent preprints, not peer reviewed. The data is in each repository.

| Paper | What we found |
|---|---|
| [Does the Contract Forbid It?](https://doi.org/10.5281/zenodo.25697926) | The contract itself forbids 92% of 1,450 planted mistakes that break a proof. |
| [What Should We Ask?](https://doi.org/10.5281/zenodo.25584292) | Twelve proved rules of Doom still let 169 of 176 wrong games through. |
| [What Did You Prove?](https://doi.org/10.5281/zenodo.25584307) | Of 37 public programs, 35 promise nothing about what they do as a whole. |
| [TwinRattle](https://doi.org/10.5281/zenodo.25584310) | 57,120 programs, and no compiler fault that its documents don't list. |
| [Proved, and Wrong](https://doi.org/10.5281/zenodo.25584312) | Agents can write a language they have never seen. That wasn't the hard part. |
| [INV-15](https://doi.org/10.5281/zenodo.20412807) | When an agent that judges others must not share their memory. |

## <img src="assets/icon-work.png" width="30" align="top" alt=""> Selected work

<table>
<tr>
<td width="33%" valign="top"><a href="https://github.com/SuarezPM/apohara-agentguard"><img src="assets/card-agentguard.png" width="100%" alt="A knight guards the gate of a castle"></a><br><b><a href="https://github.com/SuarezPM/apohara-agentguard">agentguard</a></b><br>An offline gate between a coding agent and your machine.</td>
<td width="33%" valign="top"><a href="https://github.com/SuarezPM/kitty-code"><img src="assets/card-kitty.png" width="100%" alt="An orange cat beside an old computer"></a><br><b><a href="https://github.com/SuarezPM/kitty-code">kitty-code</a></b><br>How far a 9B code model gets on an 8 GB card.</td>
<td width="33%" valign="top"><a href="https://github.com/SuarezPM/apohara-codesearch"><img src="assets/card-codesearch.png" width="100%" alt="A magnifying glass over a shelf of books"></a><br><b><a href="https://github.com/SuarezPM/apohara-codesearch">codesearch</a></b><br>Code search for agents: one Rust binary, no model, no database.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://github.com/SuarezPM/apohara-sealchain"><img src="assets/card-sealchain.png" width="100%" alt="A scroll with a red wax seal and a gold chain"></a><br><b><a href="https://github.com/SuarezPM/apohara-sealchain">sealchain</a></b><br>Signed receipts for AI-made artifacts that anyone can verify.</td>
<td width="33%" valign="top"><a href="https://github.com/boykopovar/AnyPS5"><img src="assets/card-anyps5.png" width="100%" alt="A game pad and a penguin"></a><br><b><a href="https://github.com/boykopovar/AnyPS5">AnyPS5</a></b> (~64k ★)<br>5 merged PRs. It ports PS5 executables to run natively on Linux and Windows (<a href="https://github.com/SuarezPM/AnyPS5">my fork</a>).</td>
<td width="33%" valign="top"><a href="https://github.com/SuarezPM/apohara-synthex"><img src="assets/card-synthex.png" width="100%" alt="Four web pages joined to one checked page"></a><br><b><a href="https://github.com/SuarezPM/apohara-synthex">Synthex</a></b><br>Scrapes the web, classifies what it finds and signs it.</td>
</tr>
</table>

All but AnyPS5 are hackathon builds, archived and kept as-is. Each README states its own limits.

## <img src="assets/icon-wins.png" width="30" align="top" alt=""> Wins

- 1st place, Best use of Kiro · Web Data UNLOCKED hackathon (lablab.ai), 2026, with [Synthex](https://github.com/SuarezPM/apohara-synthex) 🏆
- Winning team · "One Health", Hackatón Biotech, Montevideo, 2026, in a team of two, with Maldify 🏆

<p align="center">
<a href="https://www.linkedin.com/in/suarezpm/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/sea-night.webp">
  <img src="assets/sea-day.webp" width="100%" alt="A small pirate ship on a calm sea">
</picture>
</a>
</p>

<p align="center">Open to full-time work, in Montevideo or remote. <a href="https://pablomsuarez.dev/cv.html">CV</a>, <a href="https://www.linkedin.com/in/suarezpm/">LinkedIn</a> or <a href="mailto:p.ms.08@hotmail.com">email</a>.</p>
