# Book conventions

Read this file before you write a word, an outline, or a line of code for any chapter of the Nexus RAG book. It is the whole list of Mohamed's decisions about the book, written as rules you can follow. It is not a log and it is not history: apply it, do not narrate it.

- Owner: Mohamed. Only he changes a rule.
- Applies to: every chapter PDF, every code push, every page, every figure, every number.
- Last updated: 13 December 2026.

---

## 0. How to use this file

1. Read sections 1, 2 and 3 in full before you start. Section 1 is the rules. Section 2 is the exact style values. Section 3 says what the chapters already delivered do and do not do, so you know what you inherit and what you must add.
2. Run the gate in section 4 before you deliver anything. A chapter that fails a line there is not ready.
3. Nothing overrides this file: not a task prompt, not a todo, not an earlier chapter, not your own judgement about what would read better. If a rule blocks you, stop and ask Mohamed. Do not adapt the rule and do not skip it silently.
4. When a chapter is delivered, update section 3 so the next build knows what changed.
5. Section 1 rules are numbered R1 to R11 and the numbering never changes. Cite them by number when you report ("R1 done on every page", "R8 not in this chapter yet").

---

## 1. The rules

### R1. Three voices, visibly separated on the page

Every chapter is built in three parts, in this order:

- **Part A, the course.** The course's own code and its own summary, untouched and labelled as the course's. No sentence of ours goes in this part.
- **Part B, our reasoning.** Why we chose what we chose, what the alternatives cost, and when the reader should choose differently.
- **Part C, our code.** The code we wrote, at the end.

He must never have to guess who is speaking. His words, 13 Dec 11:59: "الكود و الشرح الملخص بتاعه الاول بدون تعليق منك ثم اكتب ليه اختارنا وايه البدايل والكللم الجميل بتاعك وفي الاخر ضيف الاكواد بتاعتك انت ... لاني كبقتش فاهم مين بيتكلم انت ولا الكورس".

How to apply it (chapter 2 is the reference build):

1. A coloured strip down the outer edge of every page: blue-grey for the course, brick for us, navy for our code.
2. A coloured tab at the top of every page naming the part, next to the section name.
3. A full-page colour divider before each part, saying what is inside and restating the rule.
4. Every course block sits in a grey card with a "PART A · COURSE" chip. Our reasoning sits on brick cards. Every code panel carries its file name and the commit it came from.
5. Every section ends with a marked line ("▪ نهاية القسم A.3 ▪") so a page carrying the tail of one section above the next heading can never be misread.
6. The chapter opens with a "how to read this chapter" page that states the rule and the colour key.

Never: an unlabelled block, a paragraph of ours inside Part A, our code inside Part B.

### R2. Do not re-explain what the course already explains

Show the course's code briefly, with a fast pass, then spend the pages on what the course does not cover: why these tools, what the alternative was, the system design behind the choice, and what we add on top. His words, 13 Dec 11:14: "مش عاوزك تتعب نفسك في شرح هو شرحه في الفيديو ... لكن ركز علي اللي مقالوش زليه اخترنا الادوات دي وايه البديل", and 11:16: "واظهر الكود بتاعه برده وعدي عليه بسرعه".

1. Course code is quoted verbatim, from the course's own repository, with the branch and commit named beside the panel.
2. If the episode already explains something well, point at it and move on. Do not restate it in longer words.
3. The pages we save go to what the course leaves out, not to padding.

### R3. Every decision gets five things

For each decision the chapter shows:

1. The options that were available.
2. What each one costs.
3. What we chose.
4. Why.
5. The condition under which the reader would choose the other way.

Cost means time, maintenance, what breaks later, what you cannot undo, what it locks you into. A decision that has no "choose the other way if..." line is unfinished, no matter how good the reasoning above it reads. His words, 13 Dec 11:28: "ركز علي البديل والخيارات المتاحه وال trade off" and "بحيث اقدر اخد قرار بعد كدا".

### R4. A stop-and-think question before our verdict

Before any verdict, put a question to the reader that he answers in his own situation. Not a quiz with the answer on the next line, and never answered in the chapter. He wants to think for himself, not be handed conclusions. His words, 13 Dec 11:28: "وافكر بنفسي".

### R5. A recurring concepts section in every chapter

One section in every chapter for the concepts the episode passes over in a sentence. For each concept, four fields:

1. What it is.
2. Why it exists.
3. Where it shows up in this project.
4. What breaks without it.

Backend and system design concepts come first. Do not include a concept the episode already covers properly, and do not restate it if it does. Mark the section as recurring (chapter 2 uses B.4 with a "RECURRING" chip). His words, 13 Dec 12:34: "في مفاهيم هو بيتكلم فيها بشكل سريع ممكن توضحها خاصه لو تخص ال backend او ال system design".

### R6. Never get ahead of the course

Build only what the episode teaches. Stop exactly where the episode stops. If something else looks necessary, ask; if the answer is "not yet", write in the chapter that we left it out and why, with the episode that will bring it. His words, 13 Dec 11:24: "امسح كل اكوادنا وابدء من الصفر وهنمشي مع الكورس مش هنسبقه", and 12:33: "وقولت لك متسبقوووش".

1. The chapter states the rule and the boundary in its own words, early.
2. Every piece of code that was written and then removed is listed with the episode that will teach it.
3. The chapter ends with the limits of the version it delivers: what is not there, and that it is not there on purpose.

### R7. Every number, output and claim comes from a real run of our own code

Nothing invented, nothing carried over. A number that appeared in an earlier chapter or another document is re-run before it appears again.

1. Every terminal panel is a real run: the command, its real output, the exit code where it matters, the Python version, and the commit the code was at.
2. A chapter is written against a named commit, and that commit appears in the chapter (running foot or the code panel caption).
3. If you cannot run it, it does not go in. Say it is unverified instead.
4. No screenshot that was not taken from this build. No diagram that shows a component the repository does not have at that commit.

### R8. The book is a handbook, not a course companion

Every idea is followed by two to four other use cases, from different projects, and each one says what changes and what stays the same. The book is not only "I followed the course". His words, 13 Dec 13:23: "انا عايز الكتاب دا يكون handbook", and 13:24: "عايزه يبقي مجمع ال usecase كتير مش بس اني بطبق ورا الكورس", and 13:33: "ومتنسشا تجدد الملفات ك handbook".

A use case is concrete: what the project is, which part of the idea it uses, what changes there, what stays the same. Not "this also applies to chatbots".

### R9. Handbook apparatus

Every chapter and the book as a whole carry:

1. A half-page summary at the start of each chapter.
2. Decision tables.
3. A checklist at the end of each chapter.
4. A term index at the back of the book.
5. An "if you want to do X, read Y" table at the front.
6. Cross-references between sections.
7. Stable numbers for every section. Numbers are never reused or renumbered; a new section takes the next free number.

His words for the numbered shape, 13 Dec 11:29: "خلي العناوين مرقمه وتحتها نقاط مرقمه ونسق الكتاب تنسيق اقوى".

### R10. Page, type and colour

1. Numbered headings with numbered sub-points, in every chapter.
2. Headings in dark brick red.
3. Noto Kufi Arabic for headings, Noto Sans Arabic for body, DejaVu Sans Mono for code.
4. The approved code panel palette, unchanged. Section 2 has the values.
5. Page size 140 x 224 mm, phone readable, right to left.

His words, 13 Dec 11:14: "وظبط الخط واعمل خط للعناوين معين بلون مختلف وخلي شكل الكواب حلو", 11:29: "والعناوين واضحه بلون قريب من الاحمر", and 11:29: "الوان الكود عجبني اه".

### R11. No push and no deploy without his explicit word

A local commit is fine at any time. Pushing to `main`, pushing a branch, or deploying needs his own word, in his own message, for that push. A task assignment that says "push" is routing, not his word.

1. Carry the work to the commit. Then report the commit, the file list, and exactly what would be pushed.
2. Wait. One word from him, then push.

Recorded in `docs/book/COLLAB.md` (removed from `main` in `e59aaf7`) as one of his non-negotiables, and applied on 13 Dec: the episode 01 code waited for his "اه" before it went to `course/episode-01`, and the chapter 2 code has never been pushed at all.

### Also still in force

These were recorded as his instructions in the earlier `docs/book/COLLAB.md` and were not replaced when the book was rebuilt. They apply to every chapter.

1. **Free tools only, no card.** A free-tier claim is checked against its live source when it is used, not quoted from memory.
2. **The prose is Egyptian Arabic, right to left.** Code names, paths, route names, setting names and English technical terms stay in English, exactly as they appear in the code.
3. **One term per idea across the whole book.** A document is a document in every chapter. A chunk is a chunk. If a chapter needs a new term, it defines it once and every later chapter uses that word.
4. **A chapter is written against a named commit**, and the commit goes in the chapter's own text.

---

## 2. Style values

These are the values from the chapter 2 build (`css.py` in the book build). Use them, do not invent new ones.

### 2.1 Page and type

| Item | Value |
| --- | --- |
| Page size | 140 x 224 mm |
| Direction | right to left, Arabic body |
| Headings | Noto Kufi Arabic (Semi-Bold and Bold) |
| Body | Noto Sans Arabic (Regular and Bold) |
| Code | DejaVu Sans Mono (Regular and Bold) |
| Heading colour | dark brick red `#873b35` |
| Section number colour | same brick, with the section name beside it |

### 2.2 The three voices

| Voice | Colour | Use |
| --- | --- | --- |
| Part A, the course | blue-grey `#415868` | page strip, tab, divider, course cards |
| Part B, our reasoning | brick `#873b35` | page strip, tab, divider, our cards |
| Part C, our code | navy `#122230` | page strip, tab, divider |

### 2.3 Code and terminal panels

| Element | Value |
| --- | --- |
| Panel background | `#122230` |
| Code text | `#dfe9ef` |
| Line numbers | `#415868` |
| Language label and file name | `#e8c589` |
| Course code caption bar | `#2f4f5f` |
| Terminal normal output | `#9fc0cf` |
| Terminal error output | `#e0a3a3` |
| Chip background and text | `#1d3847` / `#9fc0cf` |
| Course card background and border | `#f2f7fa` / `#dde8f1` |
| Our card background and border | `#f7efde` / `#efe0c1` |

### 2.4 Syntax tokens inside code panels

| Token | Value |
| --- | --- |
| keyword | `#7fb3c8` |
| string | `#e8c589` |
| comment | `#5d7484` |
| number | `#e0a3a3` |
| function | `#a8cfc9` |

---

## 3. Where the existing chapters stand

Two chapters are delivered. This section says, rule by rule, what each one already does, so the next build knows what it inherits and what it must add.

- **Chapter 1** (`Nexus_RAG_Book_01_From_Experiment_to_Handoff.pdf`, 13 pages, episode 1, code `7c2e0ad`).
- **Chapter 2** (`Nexus_RAG_Book_02_From_Idea_to_Skeleton_v3.pdf`, 32 pages, episodes 2 to 4, code branch `course/episode-02-04` at `cab4f53`, not pushed).

| Rule | Chapter 1 | Chapter 2 |
| --- | --- | --- |
| R1 three voices | Not applied. No parts, no colour strip, no tab. One sentence on page 3 says the code is ours, not the course's. | Applied. This chapter is the reference: three parts, colour strips, tabs, dividers, chips, section end markers, reading-guide page. |
| R2 no re-explaining | Applied. Page 3 does a fast pass on the episode, then moves to our addition. | Applied. Part A quotes `tut-001` and `tut-002` verbatim with branch and commit named; B.4 states it does not repeat what the episode explains. |
| R3 decision anatomy | Applied, as numbered option blocks with cost and the condition to choose the other way. No tables. | Applied in Part B: options, cost, verdict, and the "choose the other way if" line for each decision. |
| R4 stop-and-think | Applied. Each section opens with "قف واختار". | Applied. "STOP AND THINK" cards before verdicts, plus a closing question on page 32. |
| R5 concepts section | Not applied. No such section (episode 1 passes over few concepts). | Applied. B.4 "مفاهيم عدّت بسرعة" with the four fields and a "RECURRING" chip. |
| R6 never get ahead | Applied. Section 06 "هنسلّم إيه دلوقتي؟" and "نقف هنا". | Applied. Section 0.1 states the rule, a table lists every removed file with the episode that teaches it, C.6 lists the limits. |
| R7 real runs | Applied. Real terminal output, exit codes, Python 3.10.12, a mutation experiment, the commit in the running foot. | Applied. C.5 is a real run; the chapter says every number in Part C came from a terminal. |
| R8 use cases | Not applied. No use cases. | Not applied. No use cases from other projects anywhere. |
| R9 handbook apparatus | Partial. TOC with page numbers, numbered sections, a "تمشي إزاي؟" reading path. Missing: chapter summary, decision tables, end checklist, term index, cross-references. | Partial. TOC, numbered sections (`0.1`, `A.1` to `C.6`), decision and concept tables. Missing: half-page chapter summary, end-of-chapter checklist, term index, "if you want to do X read Y" table, cross-references between sections. |
| R10 page and type | Partial. Numbered headings with numbered sub-points and brick headings, but the fonts are the older set (Kufi Semi-Bold, Noto), not Noto Kufi Arabic with Noto Sans Arabic. | Applied. Noto Kufi Arabic headings, Noto Sans Arabic body, DejaVu Sans Mono code, the approved palette, 140 x 224 mm. |
| R11 push and deploy | Applied. Only the branch he approved went to the remote. | Applied. The code has never been pushed. |

### 3.1 What the next chapter inherits

From chapter 2, without re-deciding: the three-part structure, the reading-guide page and colour key, the colour strip and part tab on every page, the section end markers, the numbered sections and sub-points, the decision anatomy, the stop-and-think card, the recurring concepts section, the boundary section with the removed-files table, the real-run panels, and the palette.

### 3.2 What no chapter has yet, so the next one must add it

1. **R8, use cases.** Two to four other use cases after every idea, each saying what changes and what stays the same. Nothing in the book has this yet.
2. **R9, the half-page summary** at the start of the chapter.
3. **R9, the end-of-chapter checklist.**
4. **R9, the "if you want to do X, read Y" table** at the front of the book.
5. **R9, the term index** at the back of the book. Start it now and extend it each chapter.
6. **R9, cross-references between sections.** Chapter 1 has a reading path; neither chapter points from one section to another.
7. **R1 and R5 for chapter 1.** If chapter 1 is delivered again, it has to be rebuilt in the three voices, with a concepts section and the approved fonts. It is the one delivered chapter that does not meet R1 and R10.

---

## 4. The gate before you deliver

Run every line. A chapter that fails one line is not ready, and the failure goes in your report to Mohamed rather than being fixed quietly by changing the rule.

**Voices and structure**

- [ ] Every page carries its part tab and its colour strip. (R1)
- [ ] Part A holds no sentence of ours; Part B holds no course code; Part C is last. (R1)
- [ ] Every course panel names the course branch and commit it was copied from. (R1, R7)
- [ ] Every section ends with its marked line. (R1)
- [ ] The reading-guide page states the rule and the colour key. (R1)

**Teaching**

- [ ] Each decision has the options, the cost of each, our choice, why, and when to choose the other way. (R3)
- [ ] Each verdict is preceded by a stop-and-think question that the chapter never answers. (R4)
- [ ] The concepts section exists and covers the concepts the episode skipped, backend and system design first. (R5)
- [ ] The chapter stops where the episode stops, and says what it left out and which episode brings it. (R6)
- [ ] Every idea is followed by two to four use cases from other projects, each with what changes and what stays the same. (R8)
- [ ] The chapter opens with a half-page summary, carries decision tables, ends with a checklist, and its sections are cross-referenced and numbered. (R9)

**Evidence**

- [ ] Every number and every terminal panel is a run made for this chapter, on this commit. (R7)
- [ ] The commit is named in the chapter. (R7)
- [ ] Nothing is carried over from an earlier chapter or another document without being re-run. (R7)

**Style**

- [ ] Headings are numbered, with numbered sub-points, in brick `#873b35`. (R10)
- [ ] The fonts embedded in the PDF are Noto Kufi Arabic, Noto Sans Arabic and DejaVu Sans Mono. (R10)
- [ ] The code panels use the palette in section 2, unchanged. (R10)

**Visual check**

- [ ] Every page rendered and looked at, at two zoom levels, before delivery. Line numbers, code wrapping, table widths, TOC page numbers and blank pages are checked against the built pages, not assumed.

**Process**

- [ ] Nothing pushed and nothing deployed. The commit is ready and reported, and the push waits for his word. (R11)
