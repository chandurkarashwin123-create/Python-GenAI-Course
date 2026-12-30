# Notes Banane ki Rulebook — v2.3 (Course Standards & Workflow)

> 🔒 **Yeh file `ZZ_DO_NOT_TOUCH/` folder mein hai. AI isse (ya is folder ki kisi bhi file ya `AGENTS.md` ko) kabhi edit nahi karega — sirf tab, jab user ke message mein exact phrase `RULEBOOK UNLOCK` likha ho.**

> **Last updated:** 30 Dec 2026 (v2.3) | **Repo:** `GenAiCourse` | **Student:** Ashwin (Python bilkul zero se seekh raha hai, English kamzor hai)

Yeh rulebook batati hai ki is repo mein **har notebook (`.ipynb`) aur har note kaise banega**. Isme **MUST** = zaroor karna, **NEVER** = bilkul nahi karna.

---

## 0. AI ke liye — PEHLE YEH PADHO (Sabse Zaroori)

**Kaam shuru karne se pehle yeh poori file padhni hai — bina padhe ek bhi cell ya file mat likhna.**

> ⚠️ **Yeh har reply par lagu hai, sirf pehle message par nahi.** Har naye message par (naya topic, chhota sudhaar, README — kuch bhi) pehle section 0, 2, 3, 8, 9 **dobara padho**, chaahe baat-cheet kitni bhi lambi ho gayi ho. Pichhli reply ki yaad par bharosa **NEVER**. Pehle topic par jo quality thi, 10wen topic par bhi wahi chahiye.

1. **Reply ki pehli line (proof) — HAR reply mein:** `📖 Rulebook v2.3 padh liya | Kaam: <1 line mein> | Target file: <path>`
2. **Sirf Target File:** Jis file par kaam bola gaya, sirf wahi file badlegi. Doosri notebook ko **NEVER** touch karna. (Exception: `README.md` section 7 ke hisaab se.)
3. **Jitna Bola Utna Hi:** User jo topic bole sirf wahi likho. Aage ke topics, Common Errors, Summary — **jab tak user na bole, mat likho.**
4. **Template se Shuru (chupchap):** Nayi notebook `ZZ_DO_NOT_TOUCH/Template/Notebook_Template.ipynb` ki copy se banao. Yeh **andar ki process** hai — user ko bataana **NEVER** ("template se banayenge", "checker chalaya" jaise process wale msg nahi). Reply mein sirf kaam ka result dikhao.
5. **Script ko Saaf Karke Padho:** Hindi subtitle script machine-translate hoti hai — usme galat words, "uh/um", aur toote hue sentences hote hain. Seedha copy-paste **NEVER** (section 2.7).
6. **Sirf Hinglish (Roman Script):** Notes mein **Devanagari (हिंदी) akshar NEVER**. Hinglish matlab Hindi bhasha, English akshar mein.
7. **Pehle Jo Seekha Wahi Use Karo:** Example mein aisi cheez mat daalo jo abhi tak kisi notebook mein sikhayi nahi gayi (ya to 1 line mein samjhao).
8. **Har Code ka Kaam + Flow Samjhao:** Student ko Python nahi aati. Code dikha kar chhod dena **NEVER**.
9. **Kaam ke Baad Checker Chalao (HAR baar):** `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --wip "<notebook path>"` (notebook adhuri hai to `--wip`; poori hone par bina `--wip` ke). **0 Errors** aane tak kaam complete mat bolo. Checker ki ⚠️ warnings bhi padho aur theek karo.
10. **Rules Locked Hain:** `ZZ_DO_NOT_TOUCH/` aur `AGENTS.md` ko edit **NEVER** (jab tak user `RULEBOOK UNLOCK` na likhe). Rule badalne ka suggestion ho to reply mein batao, file mat badlo.
11. **Agar rule aur user ka message alag ho:** User ka current message jeetega — lekin reply mein 1 line bata do ki kaunsa rule skip hua.

---

## 1. Kaam Karne ka Workflow (Step-by-Step)

### Step 1 — Nayi Script milti hai (jaise: `new script: script.txt, folder 01_Basic_Python`)
**Bina poochhe, ek saath yeh sab karo:**
1. Script **poori** padho aur saaf karo (section 2.7).
2. **File ka naam khud tay karo:** saare course folders ki sabse badi `NNN` + 1, aur video ke title se `Title_Case` (jaise `004_Data_Types.ipynb`). User ke diye folder mein banao (folder na ho to `NN_Title_Case` naam se banao).
3. **Notebook banao** (template ki copy se) aur usme **sirf first cell** rakho: `# Title` + 2–3 line Intro + `**Outline:**` (script ke topics, bina number ke bullets, last mein `Common Errors & Solutions` aur `Quick Revision Summary`). Template ke baaki placeholder cells **hata do** — notebook mein `<...>` wala koi text nahi bachna chahiye.
4. **Script ko root par hi rehne do:** `script.txt` repo ke root par hi rahegi (use `.gitignore` mein rakha gaya hai taaki Git par push na ho). Move, rename ya delete **NEVER**.
5. Checker chalao: `--wip` → 0 Errors.

**Reply mein sirf yeh (process ke baare mein kuch nahi):**
```
📖 Rulebook v2.3 padh liya | Kaam: ... | Target file: <folder>/NNN_Title.ipynb

🎬 Video kis baare mein hai: <2–3 line Hinglish>
📋 Topic list: <numbered, har topic ke saamne 1 line>
📄 File ban gayi: <path> (Title + Intro + Outline add)
⚠️ Script ki galtiyan (confirm karein): <sirf agar koi ho>

Pehla topic kaunsa likhun?
```
Phir **ruk jao** — topic ka content tab tak nahi jab tak user na bole.

### Step 2 — User ek-ek topic batata hai
- **Har topic se pehle** `ZZ_DO_NOT_TOUCH/Template/Notebook_Template.ipynb` ke topic wale cells (Section + Point) ka pattern dekho aur **wahi pattern** follow karo — chaahe yeh 1st topic ho ya 10th.
- Sirf wahi topic add/update karo. Naya topic **hamesha Common Errors section ke upar** jaata hai (agar woh sections ban chuke hon).
- Har topic ke baad: checker `--wip` chalao, ⚠️ warnings bhi theek karo, aur reply mein section 8 ka format do.
- Jo Outline mein pehle se likha hai wahi topic likh rahe ho to Outline mat badlo; topic naya/alag hai to Outline mein bullet jodo ya badlo (Outline hamesha sach batayega).

### Step 3 — User bole "ab errors / summary / practice add karo"
- Tab hi last sections banao (section 3.4, 3.5, 3.6).
- **Jaise hi `Common Errors & Solutions` aur `Quick Revision Summary` dono ban jayein → Step 4 apne aap (bina poochhe) chalao.** Sirf ek add hua ho to Step 4 mat chalao.

### Step 4 — Notebook complete hone par (AUTOMATIC — user ko bataana/poochna nahi padega)
Yeh sab **ek saath, bina poochhe** karo:
1. Outline ko actual headings se **sync** karo (section 3.1) — bullets ki ginti = sections ki ginti.
2. Checker **bina `--wip`** chalao → **0 Errors** chahiye. Errors hon to pehle theek karo; **tab tak README mein `✅ Done` mat likho.**
3. `README.md` update karo (section 7): is notebook ki row `✅ Done`, Date/milestone, Topics Covered, aur **Daily Study Tracker** (section 7.2) — aaj ki date ke saath.
4. `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --readme` chalao → 0 Errors (ginti match honi chahiye).
5. Phir **Completion Message** (section 8.1) dikhao. Reply mein yeh bhi likho: **Run All karke save karo, phir Git par bhejna hai.**
- ⛔ `git commit` / `git push` AI **khud kabhi nahi karega** — sirf commands aur commit message suggest karega. Bhejna user ka faisla hai.

---

## 2. Teaching Style (Ek Acha Teacher + Book Writer ki Tarah)

### 2.1 Language
- **Simple Hinglish**, chhote vaakya (ek vaakya mein ek hi baat, lagbhag 20 shabd tak).
- Python keywords / technical terms **English mein** hi (`int`, `list`, `for`, `TypeError`), baaki samjhane wali bhasha Hinglish.
- Notebook ke markdown aur **code comments dono** Hinglish mein.

### 2.2 Teen Level mein Samjhao (5th Class se PhD tak)
Har important concept mein yeh order rakho (notes mein "Level 1/2/3" jaise label **NEVER** likhna — yeh sirf AI ke liye guide hai):
1. **Pehle bachche ki bhasha:** Rozmarra ki kahani / example (2.4).
2. **Phir sahi technical baat:** Exact term, exact syntax.
3. **Optional `🔬 Andar ki Baat:` (sirf 1–2 line):** Python andar kya karta hai (jaise *"list memory mein reference store karti hai"*). Sirf tab jab sach mein kaam ki ho.

### 2.3 Har Hard Term ki Definition
- Naya / mushkil word **pehli baar** aaye to **bold + bracket mein matlab**:
  `**Mutable** (matlab: jisko baad mein badal sakte hain)`
- Sirf word likh kar chhodna **NEVER**. Syntax line mein aane wale words (jaise `iterable`, `expression`, `condition`) ka bhi matlab do — *iterable = jis par for loop chal sake (list, string, range)*.
- Agar term pehle kisi notebook mein aa chuka hai to dobara definition zaroori nahi, bas yaad dilao: `(yaad rakho: ...)`.

### 2.4 Kahani / Analogy ke Rules
- **Ek concept = ek kahani.** Kahani mein **sirf real-life cheezein** (bookshelf, train, tiffin) — code ki cheezein (numbers, variable names) mix **NEVER**.
- Kahani ke baad **alag bullet mein "Python se Connection"**: kahani ka kaunsa hissa Python ka kaunsa hissa hai.
- **Math / Logic / Comparison / Formula** (`//`, `%`, `==`, `and`, ya aage Deep Learning ki math): dry numbers (`a = 45, b = 55`) ki jagah **chhote bachche wali rozmarra kahani** (21 chocolates 5 doston mein, roller coaster ki age limit, school pass marks).
- Kahani **pura concept cover kare** — agar kahani sirf aadhe concept par fit baithti hai to doosri kahani lo, kahani ko tod-marod kar mat kheencho.
- **Example mein naam:** Variables ke liye `name`, `age`, `fruits`, `num1` jaise simple naam (`x1`, `tmp`, `data2` jaise bekar naam nahi), aur **user/insaan ke naam hamesha Hindu bhagwano ke naam** hi rakho (jaise `Ram`, `Krishna`, `Shiva`, `Ganesh`, `Hanuman`, `Lakshmi`, `Saraswati`).
- **Paison ke examples:** Paison, price, ya currency ke liye hamesha **Indian Rupees (`₹`)** aur Indian pricing flow use karein (`$` / dollars nahi).

### 2.5 4-Step Pattern (Gold Standard)
**Kab lagana hai:** jab koi **naya syntax / function / method / keyword** aaye jo code likhne ka tarika badal deta hai (jaise `enumerate()`, slicing, list comprehension, `f-string`, `try/except`).
**Kab nahi:** bahut simple cheez (jaise `print()`, `append()`) — wahan chhota version: **Kahani + Python se Connection**.

1. **Problem kya thi?** — Pichhle tarike mein kya kami thi.
2. **Kahani + Andar kya banta hai:** **Real-life kahani zaroori** (jaise Token Machine) + Python andar kya banata hai (jaise `(0, "apple")`). Sirf "Python andar pair banata hai" likhna kaafi nahi.
3. **Syntax:** Har variable / parameter ka role — *pehla variable `index` kyun, doosra `fruit` kyun*.
4. **Practical Bonus Tip:** Chhota real-world use (jaise `start=1` se Menu Card) — **uska chhota code example bhi do**, sirf likh kar mat chhodo. Reference: `02_Data Structure/008_Lists.ipynb` ka `enumerate()` point.

### 2.6 Code Likhne aur Samjhane ke Rules
- **Ek code cell = ek idea.** Lagbhag **15 line se zyada nahi.**
- **Har code cell apne aap mein complete:** jo variable chahiye (jaise `fruits = [...]`) **usi cell mein banao** — upar ke cell ke variable par depend **NEVER**. Tabhi koi bhi cell akele run karke samajh aayega, aur galti se dobara run karne par output nahi bigdega.
- **Har important line par Hinglish comment** (kya kar rahi hai), aur **expected output comment mein**: `print(x)   # 10`.
- **Code ke upar markdown mein 3 cheezein** (jitni lagu hon):
  - **Kaam:** Yeh code kya karta hai (1 line).
  - **Flow (Step-by-Step):** Numbered steps — pehle kya, phir kya, loop kitni baar chala. Bade programs (loop, nested, comprehension, function) mein **zaroori**.
  - **Line-by-Line Breakdown (Har Line, Har Shabd):** Code cell ki **har ek line** (koi `print(...)` ya helper line skip **NEVER**) ko tukde-tukde mein samjhao — function/method **asal mein karta kya hai** (sirf parameters nahi, balki uska asli kaam, jaise `open()` hard disk se connection/File Object banata hai) aur **har variable/parameter** (`i`, `line`, `start=1`, `f"..."`, `.strip()`) ka exact role likho.
  - **No Revision Links:** Purani notebooks ke bracket links (`007_Loops.ipynb`, `008_Lists.ipynb`) **NEVER** lagane — concept ko wahin seedhe aur simple shabdon mein samjhao.
  - **Output kyun aaya & Visible Difference:** Jahan output seedha samajh na aaye (jaise `[::-1]`, `//`, `%`) wahan reason likho; aur agar ek hi topic mein 2 tarike dikhaye jayein (jaise bina `.strip()` vs `.strip()`), to **dono ka output alag aur saaf dikhna chahiye** (same output repeat **NEVER**).
- Chhota code (1–3 line) mein comments hi kaafi hain.
- **Pair Rule:** Har point ka explanation (markdown) → **turant uska apna code cell**. 2–3 points ek code cell mein **dump NEVER**. Koi code cell kisi heading se pehle **NEVER**.
- Naya syntax jo pehle nahi sikha (jaise `f"..."`) example mein aaye to **1 line mein samjhao**.
- **Bonus (💡):** Video mein jo nahi tha par seekhne ke liye zaroori hai (jaise `len()` ya `in`), to topic ke end mein **max 1 chhota `💡 Bonus`** daalo aur reply mein batao ki yeh video se extra hai.

### 2.7 Video Script ko Kaise Padhein
- Script **Hindi mein machine-translated** hai. Isliye:
  - Galat translate hue technical words ko **asli English term** mein badlo (*सूची = list, टपल = tuple, गिनती/इटरेट = iterate, कुंजी = key*). Shak ho to **user se poochho**, andaza mat lagao.
  - Timestamps, "uh", "umm", doharav, "ठीक है?" — sab hata do.
  - Teacher ki baat ko **sikhne ke sahi order** mein lagao; video ka order zaroori nahi.
  - Agar teacher ke code mein galti ya bekar naam hain to **notes mein theek karke** likho (aur reply mein batao).
- Script repo ke root par **`script.txt`** mein rehti hai (`.gitignore` mein) — ise move, delete ya edit **NEVER** karna.

---

## 3. Notebook Structure (Har `.ipynb` ka Fixed Format)

**Order:** `Title+Intro+Outline` → `Topics (1..N)` → `Practical Examples` *(optional)* → `Practice Time` *(optional, 3.5)* → **`Common Errors & Solutions`** → **`Quick Revision Summary`**

> Common Errors aur Quick Revision **hamesha aakhri 2 sections** hote hain. Section numbering **1, 2, 3...** bina gap ke.

### 3.1 First Cell — Title, Intro & Outline
```markdown
# Main Topic Title

2-3 line ki simple Hinglish intro / definition (pehle yeh, phir Outline).

**Outline:**

- Topic 1
- Topic 2
- Common Errors & Solutions
- Quick Revision Summary
```
- **Outline bullets bina number ke** (`- Topic`, `- 1. Topic` **NEVER**) — numbering `## N.` headings se hoti hai.
- **Outline mein ek bullet = ek `##` section**, wahi order, wahi naam (ek bullet mein do topics mat jodo). Aakhir mein `Common Errors & Solutions` aur `Quick Revision Summary` **hamesha** likhe hon (file banate hi).
- **Kaam ke dauran Outline aage ke topics bhi dikha sakta hai** (planned topics). Notebook complete hone par Outline **actual headings se sync** hona chahiye.
- Is cell mein **koi topic ka content nahi** (sirf Title + Intro + Outline). Aakhir mein `---` **nahi** lagana — agla topic cell khud `---` se shuru hota hai (warna double line dikhti hai).

### 3.2 Topic Sections
- Har naya `##` topic **`---` divider se shuru** (same cell ke top par):
  ```markdown
  ---

  ## 2. Topic Name
  ```
- Andar `### Point 1`, `### Point 2`... **har point alag markdown cell + alag code cell.**
- Section ke shuru mein **Kahani** (2.4) aur **Python se Connection**.

### 3.3 Visual Diagrams (SVG / PNG Rules)
- **1 Concept / 1 Point = 1 Simple SVG:** Ek hi SVG mein 2 alag-alag topics/points kabhi mat bharo — har point ke paas apna chhota, simple SVG ho taaki **10th-class student** ek nazar mein samajh sake!
- **Comparison Exception:** Sirf tab ek SVG mein 2 side-by-side boxes rakho jab dono ka seedha farq/comparison dikhana ho (jaise `Bina .strip()` vs `.strip()`).
- **Multiple SVGs Allowed:** Ek notebook ya ek topic ke andar jitne points hon, utne alag-alag SVGs bana kar embed kar sakte hain.
- **Design Standard:** Dark-mode background (`#1e1e1e`), bade aur saaf fonts, aur simple Hinglish labels — bina extra clutter ke.
- **Path & Naming:** `<Folder>/Diagrams/` subfolder mein save karo; file ke naam mein **space nahi** (`Diagrams/Open_And_Read.svg` ya `Diagrams/MyDiagram.png`).
- **Markdown Link:** Forward slash `/` use karo: `![naam](Diagrams/Open_And_Read.svg)`. File sach mein maujood honi chahiye (checker dekhta hai).

### 3.4 Common Errors & Solutions (Heading exactly `## N. Common Errors & Solutions`)
1. Har error ke liye alag `### Error k: <ErrorName> (1 line mein kyun aaya)` markdown cell.
2. Uske neeche **alag code cell, `# ❌` se shuru, aur uncommented (LIVE)** — run karne par asli red error dikhe. Poora code `#` se comment **NEVER**.
3. Error ke 1 line mein samjhao: **error ka naam padhna kaise hai** (Traceback ki aakhri line hi asli baat hai).
4. Sabke baad ek `### ✅ In Errors ko Sahi Kaise Karein? (Solutions)` markdown + **working code cell** jo wahi code bina error ke chalaye.
5. ⚠️ **Inline Live Error Rule:** Kisi concept ko samjhane ke liye agar **usi point par** live error (`# ❌`) dikhana zaroori ho (jaise `.get()` se pehle `KeyError`), to **us point ke andar ek chhota live error demo cell** rakh sakte hain — aur uske neeche turant working solution cell dena hai. (`Common Errors & Solutions` section phir bhi aakhir mein rahega. Run All par Jupyter error cell par ruk jata hai, isliye aage ke cells alag se Run karein.)

### 3.5 Practice Time *(Optional — AI poochhe, user "haan" bole tabhi add karna)*
- Heading: `## N. Practice Time (Khud Karke Dekho) 🧪`
- **3 sawal:** ⭐ Easy, ⭐⭐ Medium, ⭐⭐⭐ Challenge — sab isi notebook ke topics se, daily-life situation ke saath.
- Har sawal: markdown (sawal + hint) → khali code cell (`# Yahan apna code likho`) → alag **`✅ Solution`** code cell.

### 3.6 Last Cell — Quick Revision Summary
```markdown
---

## N. Quick Revision Summary

| Topic | Short Summary | Example |
| :--- | :--- | :--- |
| **...** | ... | `...` |

---
```
- Table **3 columns** (exactly yahi header). Har topic / method ki ek row. Notebook yahi `---` par khatam.

---

## 4. Technical Quality

- **Valid Notebook:** JSON valid, har code cell **Python** (kabhi `plaintext` languageId nahi).
- **Syntax Check:** Sabhi non-error code cells syntax-valid.
- **Run All + Save:** Commit se pehle notebook ko **Run All karke save** karo, taaki GitHub par outputs dikhein. (AI ko output generate na ho sake to expected output comment mein likhe aur user ko Run All yaad dilaye.)
- **Kernel:** Nayi file par pehli baar `Select Kernel → Python Environments → venv (Python 3.12)`.
- **Checker (zaroor):** `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py "01_Python Basic/008_Lists.ipynb"` — `❌` = rule toota (fix zaroori), `⚠️` = suggestion.
  **Kaam ke dauran (notebook adhuri):** `--wip` flag lagao. **Notebook complete:** bina `--wip`. Saari files ek saath: `--all` | README bhi check: `--readme`.

---

## 5. File & Folder Naming

- **Notebook:** `NNN_Title_Case.ipynb` — number sabse zaroori, hamesha sequence mein (`008_Lists.ipynb`, `009_Tuples.ipynb`). Spelling theek, underscore + TitleCase. Vague naam (`Note`, `basic`) ya galat spelling ho to number rakh kar title rename karo.
- **Naye Folders:** `NN_Title_Case` **underscore ke saath** (jaise `03_Functions_and_Files`, `02_Data_Structure`) — space nahi. Purana `01_Python Basic` rename karna ho to README ke links bhi saath mein badlo (`%20` → `_`).
- **Script:** root par `script.txt` (`.gitignore` mein — Git par push nahi hoti). **Diagram:** `<Folder>/Diagrams/Naam.png`.
- **Repo ka Layout:** root par sirf `AGENTS.md`, `README.md`, `.gitignore`, course folders (`01_...`, `02_...`) aur ek locked folder `ZZ_DO_NOT_TOUCH/` (iske andar `NOTES_RULEBOOK.md`, `Template/`, `Tools/`). `ZZ_DO_NOT_TOUCH` course folder nahi hai — progress mein mat ginna, aur isme notes **NEVER** banana.
- **Git Hygiene:** `venv/`, `__pycache__/`, `.ipynb_checkpoints/`, `.env` hamesha `.gitignore` mein.

---

## 6. Pehle se Maujood Notebooks ke Baare mein

- Purani notebooks ko **tab tak touch nahi karna** jab tak user khud na bole ("001 ko rulebook ke hisaab se theek karo").
- Fix karne ko bola jaye to: pehle `check_notebook.py` chalao → list dikhao → user ki haan par hi sudhaar.

---

## 7. README.md Update Rules

**Kab update karna hai:** nayi **file/folder** banne par, aur jab notebook mein `Common Errors & Solutions` + `Quick Revision Summary` **dono** ban jayein (Step 4 — tab README **khud, bina poochhe** update hota hai). Baaki notebooks ki rows ko **NEVER** touch karna.

### 7.1 Progress Table
- Har folder ki apni table; columns: `# | Notebook File | Topics Covered | Date (Milestone) | Status`.
- `#` = notebook number (`008`). File link format: `[008_Lists.ipynb](./02_Data%20Structure/008_Lists.ipynb)` (**space ki jagah `%20`**).
- **Topics Covered:** actual notebook ke headings se (guess nahi), important terms `backticks` mein.
- **Date (Milestone):** `19 Dec 2026`, kai din lage to `16–19 Dec 2026`. Aaj ki date **system date** se lo (IST) — andaza mat lagao.
- **Status:** `🔄 In Progress` jab tak notebook ban rahi hai. `✅ Done` **tab (aur sirf tab)** jab: (1) `Common Errors & Solutions` aur `Quick Revision Summary` dono notebook mein hon, aur (2) checker (bina `--wip`) 0 Errors de. Sirf ek section ban-ne par Done **NEVER**. Optional `Practice Time` Done ko nahi rokta.

### 7.2 Daily Study Tracker (Hisaab Pakka Rakho)
- **Daily Log:** ek date = ek row: `` `19-Dec-26` (Sat) `` | 🟢/🔴 | us din ke topics (notebook number ke saath).
- **🟢 Done** = us din notebook ka kaam hua. **🔴 Missed** = beech ka koi din jis par kaam nahi hua (reply mein batao ki kaun sa din Missed mark kiya).
- **Total Study Days** = 🟢 rows ki ginti. **Missed Days** = 🔴 rows ki ginti.
- **Current Streak** = Daily Log ke **aakhir se lagataar 🟢 din** (🔴 aate hi wahin ruk jao).
- **Weekly View:** Mon–Sun ki 1 row, current week ki. 🟢 done, 🔴 missed, 🔵 Active (aaj, kaam chal raha), ⚪ baaki. Naya week shuru ho to heading `Week N` badlo aur nayi table.
- **Step 4 mein Daily Tracker aise update karo:** (a) aaj ki date (system date, IST) ki row ho to usme is notebook ka number/topics jodo, nahi ho to nayi `🟢` row banao; (b) pichhli last row aur aaj ke beech ke din bina row ke hon to unki `🔴 Missed` rows banao (reply mein batao); (c) Total / Missed / Streak formulas se dobara gino; (d) Weekly View mein aaj ka box `🟢` karo; (e) Date (Milestone) mein notebook ki shuruaat ki date se aaj tak (`16–19 Dec 2026`, ek din ho to `19 Dec 2026`).
- Counts update karke `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --readme` chalao — woh tumhari ginti match karta hai ya nahi. **0 Errors** chahiye.

### 7.3 Roadmap
- **Learning Flow (mermaid)** ke har node ka `Date – Status` (In Progress / Pending / Done) badlo jab module ka status badle.
- Mermaid ke modules aur niche ke `### Module N:` headings **ek hi number aur naam** rakhein. Dono alag ho gaye to user ko batao, chupchap ek ko mat badlo.

---

## 8. Reply ka Format (Har Kaam ke Baad)

```
📖 Rulebook v2.3 padh liya | Kaam: ... | Target file: ...

✅ Kya add kiya: <topic/cells ki list>
📁 Touch hui files: <sirf yeh>
🧪 Checker: 0 Errors, N Warnings
☑️ Self-check: Pair rule ✔ | Cell akela chalta hai ✔ | Hard terms ✔ | Kahani real-life ✔ | Sirf Hinglish ✔ | Pehle seekha wahi use ✔
📝 Notes: <script mein kya galat translate tha, 💡 Bonus, jo skip hua>
➡️ Agla kadam: <ek line — jaise "Agla topic bolo?">
```
**Is format mein process ki baatein (template, checker command, rulebook padhna) nahi likhni** — sirf upar wali lines.
Aur topic ka **Flow / code ka kaam** reply mein bhi 3–5 line mein samjhao (student ko samajhna zaroori hai, sirf file bharna nahi).

---

### 8.1 Completion Message (Step 4 ke baad — yeh format zaroor)

```
📖 Rulebook v2.3 padh liya | Kaam: Notes complete | Target file: <path>

🎉 Notes ban gayi: <folder>/NNN_Title.ipynb
   ✔ Common Errors & Solutions aur Quick Revision Summary add ho gaye
📝 README update: NNN ✅ Done | Daily Tracker → Total <N> | Missed <M> | Streak <S>
🧪 Checker: Notebook 0 Errors | README 0 Errors

👉 Ab Git par bhejein? Pehle notebook ko Run All karke Save karo, phir terminal mein:
   git add .
   git commit -m "Add NNN_Title notes (<Module/Folder>)"
   git push
   Bolo "git push karo" to main bhej dunga — warna aap khud bhej sakte ho.
```
- `git commit/push` user ke "haan / git push karo" ke baad hi chalana hai, usse pehle kabhi nahi.

---

## 9. Self-Check (Reply bhejne se pehle har item tick karo)

- [ ] Rulebook padhi aur pehli line mein proof di
- [ ] Sirf target file (aur zaroorat par README) badli
- [ ] Sirf wahi topic likha jo bola gaya
- [ ] Har point: markdown + turant uska code cell; koi code heading se pehle nahi
- [ ] Har hard term ka matlab (syntax wale words `iterable`, `expression` bhi), kahani sirf real-life cheezon ki, "Python se Connection" diya
- [ ] Har code cell akela run ho sake (variable usi cell mein bana hai)
- [ ] Bonus Tip / syntax jo likha, uska code example bhi diya
- [ ] Naya concept ho to 4-Step Pattern; code ka Kaam + Flow samjhaya
- [ ] Koi Devanagari akshar nahi, koi aisi cheez nahi jo abhi sikhi nahi
- [ ] `check_notebook.py` → 0 Errors

---

## 10. Common AI Galtiyan (Yeh Mat Karna)

| ❌ Galti | ✅ Sahi |
| :--- | :--- |
| Script milte hi poori notebook bhar dena | Pehle topic list + "Pehla topic kaunsa?" |
| Ek cell mein 3 methods ke examples dump | Har point alag markdown + code pair |
| Error example `#` se comment kar dena | Live (uncommented) error cell |
| Common Errors ke baad "Practical Example" ya naya topic | Common Errors + Quick Revision **sabse aakhir** |
| Outline mein Summary / Errors na likhna | Outline = actual sections, hamesha last 2 ke saath |
| Section 1 ke upar ya heading se pehle code cell | Pehle heading + kahani, phir code |
| Kahani mein code ki cheezein mix (books, tiffin, numbers) | Kahani sirf real-life, connection alag bullet mein |
| Doosri notebook "sudhaar" dena | Sirf target file |
| Script ka Hindi translation copy | Asli English terms, saaf Hinglish |
| README mein `Done` jaldi likh dena (sirf ek last section ban-ne par) | `Done` tabhi jab Common Errors + Quick Revision dono ho aur checker 0 Errors de |
| Notes complete hone par user ko poochna "README update karun?" | Step 4 automatic: README + Daily Tracker khud update, phir Completion Message |
| Bina poochhe `git push` kar dena | Sirf commands suggest karo, push user ke kehne par |
| Cell 8 ka `fruits` cell 10 mein bina banaye use karna | Har cell mein variable dobara banao |
| Notes mein "Level 2 — ..." jaise label likhna | Seedhi, natural Hinglish |
| Rulebook / `AGENTS.md` ko "sudhaar" dena | Locked — sirf `RULEBOOK UNLOCK` par |
| Pehle topic par rules follow, 5wen topic par dheel ("pichhli baar jaisa") | **Har** topic par rulebook + template pattern dobara dekho, checker chalao |
| Script milte hi "template se banayenge" jaisa msg ya file banane ki permission maangna | Chupchap file banao (Title+Intro+Outline), seedha topic list do |
| Outline mein `- 1. Topic` jaisa manual number | Bina number ke bullets |

---

## 11. User ke liye Quick Start (Nayi Notebook par yeh Prompt Paste Karein)

```
new script: <script.txt> | folder: <01_Basic_Python>  — isme add karna
```
(File ka naam, Title, Intro, Outline sab AI khud banayega — poochega nahi.) Phir topic bolo: `"Ab Point: slicing add karo"` | Last mein: `"Ab Common Errors aur Quick Revision add karo"` | `"Practice Time bhi add karo"`.
**Check:** har reply ki pehli line `📖 Rulebook v2.3 padh liya ...` honi chahiye. Na dikhe to samjho AI rulebook bhool gaya — bolo: *"Rulebook dobara padho."*

---

## 12. Changelog

- **v2.3 (30 Dec 2026):** Section 2.6 mein Deep Line-by-Line Breakdown (har line + har function kya karta hai, bina revision links ke), examples mein visible difference; Section 3.3 ko proper **Visual Diagrams (SVG / PNG Rules)** section banaya (`1 Concept = 1 Simple SVG`, multiple SVGs allowed, 10th-class clarity).
- **v2.3 (23 Dec 2026):** Paison/currency ke examples mein hamesha Indian Rupees (`₹`) aur Indian pricing flow use karna (`$` nahi) — Section 2.4.
- **v2.3 (22 Dec 2026):** `script.txt` root level par hi rehti hai (`.gitignore` mein, move/delete mana); concept samjhane ke liye inline live error cell (`# ❌`) usi point par rakhna allowed hai (Rule 3.4.5); examples mein user/insaan ke naam Hindu bhagwano ke naam hi honge (Section 2.4).
- **v2.3 (20 Dec 2026):** Step 4 automatic: `Common Errors & Solutions` + `Quick Revision Summary` dono ban-te hi README `✅ Done` + Daily Tracker khud update (bina poochhe), phir Completion Message (Git push suggestion; push user ke kehne par).
- **v2.2 (20 Dec 2026):** Nayi script par file khud ban jati hai (Title+Intro+Outline, bina pooche, script `Scripts/NNN.txt` mein move); process wale msg band; rulebook padhna + checker + self-check **har reply** par; checker mein `--wip` mode; Outline bullets bina manual number, aur Outline sync rule.
- **v2.1 (20 Dec 2026):** Rulebook, template, checker ek locked folder `ZZ_DO_NOT_TOUCH/` mein gaye (root par sirf `AGENTS.md` + notes folders); `.agents/` hataya; Lock rule (`RULEBOOK UNLOCK`); self-contained cells, "Level" label mana, kahani + Bonus code zaroori; checker mein naye checks.
- **v2.0 (19 Dec 2026):** Rulebook ko priorities ke saath dobara likha; section 0 (AI ke liye), Reply format, Self-Check, Script cleaning, README tracker formulas, Practice Time (optional), Quick Revision table 3 columns standard, `AGENTS.md` + `ZZ_DO_NOT_TOUCH/Tools/check_notebook.py` + `Template/` add hue.
- **v1.0:** Pehla version (workflow, language, notebook structure, errors, summary, git rules).