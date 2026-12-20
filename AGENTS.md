# AGENTS.md — Is Repo par Kaam Shuru Karne se Pehle (AI ke liye)

Yeh repo ek **Hinglish Gen-AI course ki study notes** hain. Student Python zero se seekh raha hai.

## 🔒 LOCKED — Yeh file aur `ZZ_DO_NOT_TOUCH/` folder edit **NEVER**

`AGENTS.md` aur `ZZ_DO_NOT_TOUCH/` (rulebook, template, checker) ko badalna, rename, delete ya "improve" karna mana hai.
Sirf tab, jab user ke message mein exact phrase **`RULEBOOK UNLOCK`** likha ho. Rule badalna ho to reply mein suggestion likho, file mat badlo.

## STOP — Kuch bhi likhne / badalne se pehle (HAR message par, sirf pehle par nahi)

Chaahe conversation kitni bhi lambi ho: **har naye message par** rulebook dobara padho (section 0, 2, 3, 8, 9) aur pehli line mein proof do. Pichhli yaad par bharosa mat karo.

1. **`ZZ_DO_NOT_TOUCH/NOTES_RULEBOOK.md` poori padho** (file-read tool se, andaza mat lagao). Agar file nahi padh paye to user ko bolo, kaam shuru mat karo.
2. Reply ki **pehli line** yeh honi chahiye:
   `📖 Rulebook v2.3 padh liya | Kaam: <1 line> | Target file: <path>`
3. Nayi script milne par **bina poochhe** file banao (template ki copy, sirf Title+Intro+Outline) aur topic list do — template/process ke baare mein user ko kuch mat batao.
4. Kaam ke baad chalao: `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --wip "<notebook path>"` (notebook poori ho gayi to bina `--wip`) — **0 Errors** aane tak kaam complete mat bolo.

## 5 Sabse Zaroori Rules (poori list rulebook mein hai)

- Sirf **target file** badlo (exception: `README.md`, rulebook section 7).
- Sirf wahi **topic** likho jo user bole; nayi script par file banakar topic list do aur ruk jao.
- Notes **Roman Hinglish** mein, **Devanagari nahi**; har hard term ka matlab; kahani sirf real-life cheezon ki.
- Har point: **markdown explanation → turant uska code cell**; har code cell akela run ho sake; code ka kaam + flow samjhao.
- Common Errors aur Quick Revision **hamesha aakhri 2 sections**; error cells **live** (uncommented).
- **Dono last sections ban-te hi (bina poochhe):** README mein `✅ Done` + Daily Tracker update, checker 0 Errors, phir Completion Message (rulebook 8.1). `git push` khud kabhi nahi — sirf suggest.