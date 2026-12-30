# Activities: talks, media, events, milestones

This file is public (it is uploaded with the page). `build.py` makes the news on the first tab and the lists of talks,
interviews and events on the Vita tab from it. `ENGINE/tools/cv.py` takes the talks, interviews and events into the full CV.
Papers do not belong here; they are in `publications.json`.

**To add something:** one row at the top of the table.

- `date`: YYYY, YYYY-MM or YYYY-MM-DD. The page shows the month and the year.
- `kind`: `talk`, `media` (podcast, interview, panel discussion), `event` (organized) or `milestone` (news only, not on the Vita tab).
- `what`: title in its own language. `where`: event, place or programme.
- `link`: recording or page; may stay empty.
- `news`: the sentence for the news. Empty = not in the news. A part in [square brackets] becomes the link.
  A second link is written in full: [text](address); this works in `where` too.

| date | kind | what | where | link | news |
|---|---|---|---|---|---|
| 2027-02 | milestone | JSPS fellowship | Waseda University, Tokyo | #japan | From February to August I will be at [Waseda University](https://www.waseda.jp/top/en/) in Tokyo as a JSPS fellow, hosted by [Prof. Atsushi Tago](https://a-tago.github.io/). [More about the stay] |
| 2027-01 | event | CENTRAL workshop | Prague, 18–19 January 2027 | https://pless.cz/central2027/ | [CENTRAL workshop] in Prague, 18–19 January. |
| 2026-12-27 | milestone | Guide to the JSPS fellowship | | jsps.html | I have written a guide for those who are thinking about a JSPS fellowship, [in English] and [in Czech](jsps-cz.html). |
| 2026-12-15 | media | Proč nevěříme zabijáckým dronům? A přichází konec jaderného tabu? | Podcast 10:35, with Michal Smetana and Ondřej Rosendorf | https://www.youtube.com/watch?v=tTBo04JsUa8 | [Michal Smetana](https://www.prcprague.cz/michal-smetana), [Ondřej Rosendorf](https://www.prcprague.cz/ondrej-rosendorf) and I talked about killer drones, the nuclear taboo and survey experiments [in the podcast 10:35] (in Czech). |
| 2026-09-28 | event | BRAINSTORM meeting on the metascience of behavior change | Prague, 28–29 September 2026 | https://pless.cz/archives/1625 | I organized the [BRAINSTORM meeting] on the metascience of behavior change in Prague, 28–29 September. |
| 2026-09-17 | talk | Morální hodnocení používání AI: od zabijáckých robotů po psaní článků (The moral judgment of the use of AI: from killer robots to writing papers) | Invited keynote, [SPAO conference](https://www.spao.eu/), Stará Lesná | https://pless.cz/archives/1660 | Invited keynote at the [SPAO conference](https://www.spao.eu/) in Stará Lesná, on the moral judgment of using AI, from killer robots to writing papers ([summary] in Czech). |
| 2026-07-21 | milestone | SIPS Commendation | Society for the Improvement of Psychological Science | https://improvingpsych.org/2026/07/21/sips-2026-awards-announced/ | Our [paper on the responsible use of generative AI](#paper/10.1007/s43681-025-00768-8) in research received [a Commendation] from the Society for the Improvement of Psychological Science (SIPS). |
| 2025-09 | milestone | PhD in social psychology | Faculty of Arts, Charles University | | I finished my PhD in social psychology at the Faculty of Arts, Charles University. |
| 2025-06-25 | media | Dá se věřit psychologickým experimentům? | Jadrná věda (TALK), with Štěpán Bahník | https://www.youtube.com/watch?v=VtFc5tIX6oI | Štěpán Bahník and I talked about errors and fraud in psychological research [in the show Jadrná věda] (in Czech). |
| 2025 | milestone | Robert B. Cialdini Prize | Society for Personality and Social Psychology | https://spsp.org/membership/awards/outstanding-contributions/cialdini-prize | Our [global study on climate change interventions](#paper/10.1126/sciadv.adj5778) in 63 countries received [the Robert B. Cialdini Prize] of the Society for Personality and Social Psychology. |
| 2025 | milestone | MICROCODE | ERC Starting Grant of Michal Smetana | https://www.prcprague.cz/microcode-erc | I joined [MICROCODE], an ERC project led by [Michal Smetana](https://www.prcprague.cz/michal-smetana). |
| 2023-12-12 | media | Replikační krize ve vědě | Panel discussion, Faculty of Physical Culture, Palacký University Olomouc | https://www.youtube.com/watch?v=dlcUV4g-am4 | A [panel discussion on the replication crisis] at Palacký University in Olomouc (in Czech). |
| 2023-02-24 | media | Otevřená věda aneb Jak se vypořádat s replikační krizí | Open Science Podcast, Charles University, with Vít Třebický | https://open.spotify.com/episode/5RZLRb6hLPZrguAadcWcmB | Vít Třebický and I talked about open science and the replication crisis [in the Open Science Podcast] of Charles University (in Czech). |
| 2022 | milestone | Dean's Award for Best Publication, 1st place | Faculty of Business Administration, VŠE | | Dean's Award for the best publication, first place, at the Faculty of Business Administration, Prague University of Economics and Business. |
| 2020-11-27 | talk | Poučení z replikační krize v psychologii | Pátečníci, Czech Skeptics' Club Sisyfos, online | https://www.youtube.com/watch?v=bAj64mpM3fI | An online talk for Pátečníci of the Czech Skeptics' Club on [what we have learned from the replication crisis in psychology] (in Czech). |
| 2018-02-22 | media | Mazání internetového obsahu | Rozpravy, panel discussion, Faculty of Social Sciences, Charles University | https://www.youtube.com/watch?v=QWMGwHrnqqE | A [panel discussion on people who delete content from the internet], after the documentary The Cleaners (in Czech). |
| 2018 | milestone | Peace Research Center Prague | Charles University | https://www.prcprague.cz/ | I joined the [Peace Research Center Prague]. |
| 2017-10-17 | talk | Kde končí věda a začíná pseudověda | Kritické myšlení 2017, GrowJOB Institute, Prague | https://slideslive.com/38903263/kde-konci-veda-a-zacina-pseudoveda | A talk at the conference Kritické myšlení in Prague on [where science ends and pseudoscience begins] (in Czech). |
| 2017-03-30 | media | Jak si s námi hraje neuromarketing? | Rozpravy, panel discussion, Faculty of Social Sciences, Charles University | https://www.youtube.com/watch?v=fh-A1uEso40 | A [panel discussion on neuromarketing] at the Faculty of Social Sciences (in Czech). |
| 2016-03-30 | talk | Jak znovu věřit výsledkům v psychologické vědě? | Společnost pro kognitivní vědu a filosofii, Prague | https://slideslive.com/38896356/jak-znovu-verit-vysledkum-v-psychologicke-vede | A talk for the Czech Society for Cognitive Science and Philosophy on [how to trust the results of psychology again] (in Czech). |
| 2016 | milestone | Faculty of Social Sciences | Charles University | | I started to teach and do research at the Faculty of Social Sciences, Charles University. |
| 2015-10 | milestone | Erasmus+ stay | University of Vienna | https://psychologie.univie.ac.at/en/ | A research stay at the [Faculty of Psychology], University of Vienna, until June 2016. |
| 2015-03-28 | talk | Vliv emocí na morální hodnocení | 12th conference of the Czech Association of Psychology Students (ČASP) | https://slideslive.com/38893281/vliv-emoci-na-moralni-hodnoceni | A talk at the conference of the Czech Association of Psychology Students on [how emotions influence moral judgment] (in Czech). |
| 2013-11-04 | media | Studenti zahájili činnost experimentální laboratoře | Interview, iForum, Charles University | https://iforum.cuni.cz/IFORUM-14822.html | The university magazine iForum published [an interview about our new laboratory] (in Czech). |
| 2013-10-29 | media | Universum: Studenti FF UK ověří morální chování opilých | Czech Radio, Radio Wave | https://wave.rozhlas.cz/universum-studenti-ff-uk-overi-moralni-chovani-opilych-5240823 | I talked about PLESS and our first studies [on Radio Wave] (in Czech). |
| 2013-09 | milestone | PLESS | Charles University | https://www.pless.cz/ | Štěpán Bahník and I founded [PLESS], the Prague Laboratory for Experimental Social Sciences. |
