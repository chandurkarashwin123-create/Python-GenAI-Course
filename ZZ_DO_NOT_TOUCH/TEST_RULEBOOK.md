# Practice Test Paper Banane ki Rulebook — v1.0

> 🔒 **Yeh file `ZZ_DO_NOT_TOUCH/` folder mein hai. AI isse (ya is folder ki kisi bhi file ya `AGENTS.md` ko) kabhi edit nahi karega — sirf tab, jab user ke message mein exact phrase `RULEBOOK UNLOCK` likha ho.**

> **Last updated:** 26 Dec 2026 (v1.0) | **Repo:** `GenAiCourse` | **Student:** Ashwin

Yeh rulebook batati hai ki jab student kisi folder ya topic ka **Practice Test Paper** maange, to `.ipynb` test notebook kaise banegi.

---

## 0. AI ke liye — PEHLE YEH PADHO

Har baar jab user **Test Paper** banane ya **Test Check** karne ko bole:
1. Pehle yeh file (`ZZ_DO_NOT_TOUCH/TEST_RULEBOOK.md`) padho.
2. Reply ki **pehli line (proof)** yeh honi chahiye:
   `📝 Test Rulebook v1.0 padh liya | Kaam: <1 line mein> | Target file: 00_Test_Papers/<NNN>_<Topic>_Test_Paper.ipynb`
3. Sirf target folder ki `.ipynb` notes ko **poora padh kar samjho** — koi topic ya point skip **NEVER**.

---

## 1. File Location & Naming

- **Folder:** Saare test papers **`00_Test_Papers/`** folder mein banenge.
- **File Name:** `NNN_<Folder_Topic>_Test_Paper.ipynb` — jahan `NNN` target module folder ke number par based hogi (`01_Basic_Python` → `001_Basic_Python_Test_Paper.ipynb`, `02_Python_Control_Flow` → `002_Control_Flow_Test_Paper.ipynb`, `05_...` → `005_...`). Isse lesson notebooks ki numbering (`001..017, 018...`) se kabhi clash nahi hota.

---

## 2. Test Paper Banana (Step-by-Step)

1. **Target Folder ki Saari Notes Padho:**
   - Jis folder (ya folders) ka test paper maanga gaya hai, uski har `.ipynb` file ke saare `## N.` topics aur `### Point` headings aur concepts ko dhyan se padho.
   - Sirf wahi Python concepts use karo jo us folder (ya usse pehle ke folders) mein sikhaye gaye hain.
2. **Har Topic / Point par Kam se Kam 5 Questions:**
   - Har `## N.` section mein **kam se kam 5 alag-alag questions** hone zaroori hain:
     - **2 × ⭐ Easy** (basic syntax / seedha kaam)
     - **2 × ⭐⭐ Medium** (logic / real-life chhota program)
     - **1 × ⭐⭐⭐ Challenge** (multiple concepts milakar real-world problem)
3. **Question → Code Cell Pair (Sabse Zaroori):**
   - Pehle **Question ka markdown cell** (`⭐ **Q1:** ...`), aur uske **turant neeche** code likhne ke liye **apna khali code cell** (`# Q1: Yahan apna code likho`).
   - 2 questions ko ek hi markdown cell mein dump **NEVER**.
   - **No Spoilers:** Questions ke neeche `✅ Solution` cells **NEVER** daalna, taaki student khud solve karke practice kar sake.
4. **Language, Naam aur Currency Standards:**
   - **Sirf Roman Hinglish** (Devanagari/हिंदी akshar **NEVER**).
   - **Insaan / User ke naam:** Hamesha Hindu bhagwano ke naam (`Ram`, `Krishna`, `Shiva`, `Ganesh`, `Hanuman`, `Lakshmi`, `Saraswati`).
   - **Paison ke examples:** Hamesha **Indian Rupees (`₹`)** aur Indian pricing flow (`$` nahi).
5. **First Cell Format:**
   - `# <Topic / Module> — Practice Test Paper 📝`
   - 2–3 line Intro (kin notebooks par based hai aur kaise solve karna hai).
   - `**Outline:**` (bina number ke bullets, har `## N.` section ke naam se match karte hue).
6. **Validation (Zaroor Chalao):**
   - `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --test "00_Test_Papers/<file>.ipynb"` → **0 Errors** chahiye.
7. **`README.md` Update:**
   - **`00_Test_Papers/`** table mein nayi row add karo (`✅ Done`, aaj ki date, topics/question count).
   - **Daily Study Tracker** (aaj ki date ki row aur counts) update karo.
   - `python ZZ_DO_NOT_TOUCH/Tools/check_notebook.py --readme` → **0 Errors** chahiye.
   - `git push` khud kabhi nahi — sirf command suggest karo.

---

## 3. Test Check Karne ka Tarika (`"mera test check karo"`)

Jab student test paper solve karke bole **"mera test check karo"**:
1. Test notebook ke saare code cells padho aur check karo kaunse cells solve kiye gaye hain aur kaunse khali hain.
2. Solved questions ko verify karke **Score (`X / Total`)** batao.
3. Har galat ya adhure jawab ke liye 1–2 line mein Hinglish feedback + sahi hint do.
4. Student ke likhe code cells ko bina poochhe overwrite **NEVER** karna.

---

## 4. Changelog

- **v1.0 (26 Dec 2026):** `00_Test_Papers/` mein file numbering target module folder par based kar di (`01_...` → `001_...`, `02_...` → `002_...`).
- **v1.0 (26 Dec 2026):** `00_Test_Papers/` folder ke liye Practice Test Paper rulebook banayi (`>= 5` questions per topic, Question → Blank Code cell pair, no spoilers, `--test` checker mode, aur `"mera test check karo"` workflow).
