# MYP Math @ DIA

A mathematics resource website I am making for the DP and MYP math teacher at my school, at her request. It gives students one organised place to find key results, worked examples, practice questions, study materials and past-paper links for each topic.

**[View the review version](https://sites.google.com/diatz.cc/mypmathdia-review)** (Google Sites, no sign-in needed)

![Home page of the site](screenshots/home.png)

## Status

In progress. The review version is for the teacher to check before the school's main site is updated.

- [x] Ten MYP topic pages
- [x] DP Math pages for SL and HL
- [x] A themed header for every area
- [ ] Teacher review of the maths, especially the DP pages
- [ ] DP coordinator check of the exam weightings and calculator rules
- [ ] Sign-in-only areas for teachers, students and parents
- [ ] Update the school's main site

Please don't rely on the results, answers or exam information until the review is finished.

## What's on the site

| Section | Pages |
|---|---|
| Middle School (MYP) | Number Theory, Algebraic Reasoning, Geometry and Measurement, Statistics, Probability |
| High School (MYP Standard and Extended) | Number Theory, Algebraic Reasoning, Geometry, Statistics, Probability |
| DP Math | Course guide, Standard Level (SL), Higher Level (HL) |

The SL and HL pages each cover both IB courses: Analysis and approaches (AA) and Applications and interpretation (AI).

![Key results on the DP Math SL page](screenshots/dp-sl.png)

## How it's made

The site runs on Google Sites, so the school can edit it without code. Each topic page holds one self-contained HTML block with its own CSS and JavaScript, pasted in with **Insert > Embed > Embed code**. The blocks adapt to phone screens.

The header images are drawn in Python. For example, the Number Theory header is a spiral of whole numbers with the primes highlighted:

![Number Theory header](screenshots/number-theory-header.png)

| Folder | Contents |
|---|---|
| `pages/` | The HTML block for each topic page |
| `headers/` | Finished header images |
| `tools/` | Python scripts that draw the headers |
| `screenshots/` | Images used in this README |

This repository is a copy of the site's code, not a live connection. Changes here have to be pasted into Google Sites by hand, and edits made in Google Sites have to be copied back.

### Preview a page

Download the repository and open any file in `pages/` in a browser.

### Redraw the headers

This needs Python with Pillow, on Windows because the scripts use its built-in fonts. From the repository's main folder:

```
pip install pillow
python tools/topics.py
python tools/dp.py
python tools/number_theory.py
python tools/community.py
```

## Credits

- Made by Ariel Philip Chitaunga, with help from Claude (Anthropic) on the page code, header images and draft maths content.
- Practice and study links go to other organisations' websites, including Corbettmaths, Maths Genie, Save My Exams, Maths Is Fun, Khan Academy, Revision Village and Physics & Maths Tutor. Their material belongs to them.
- Past papers are linked, not copied into this repository.
- This is a school project and is not affiliated with or endorsed by the International Baccalaureate.
