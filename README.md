# math-courses

One GitHub repository for all courses:
**Honors Precalculus · College Algebra · Math Club**

Deployed as a single GitHub Pages site at:
`https://YOUR-USERNAME.github.io/math-courses/`

---

## Folder Structure

```
math-courses/
├── _quarto.yml              ← site config + all three sidebars (edit here to add pages)
├── index.qmd                ← landing page
├── assets/
│   └── styles.scss          ← ONE stylesheet for all courses (tags, colors, boxes)
│
├── honors-precalc/
│   ├── index.qmd
│   ├── course-info/
│   ├── modules/
│   │   ├── 01-functions/
│   │   │   ├── index.qmd    ← module overview (concepts + objectives)
│   │   │   ├── F1-behavior.qmd
│   │   │   └── ...
│   │   └── ...
│   └── reference/
│
├── college-algebra/
│   ├── index.qmd
│   ├── course-info/
│   ├── modules/
│   └── reference/
│
└── math-club/
    ├── index.qmd
    ├── problems/
    ├── competition/
    ├── explorations/
    └── resources/
```

---

## One-Time Setup (~30 min)

### 1. Install Quarto
[quarto.org/docs/get-started](https://quarto.org/docs/get-started/) — free,
no other software required.

### 2. Create the GitHub repo
```bash
git init
git add .
git commit -m "initial commit"
# create repo at github.com, then:
git remote add origin https://github.com/YOUR-USERNAME/math-courses.git
git push -u origin main
```

### 3. Enable GitHub Pages
Repo → **Settings → Pages → Source: Deploy from branch →
Branch: `main`, Folder: `/docs`**

Your site will be live at `https://YOUR-USERNAME.github.io/math-courses/`

### 4. Preview locally
```bash
quarto preview
```
Opens at `http://localhost:4848`. Live-reloads on save.

---

## Day-to-Day Workflow

### Writing math
LaTeX transfers directly from Overleaf — just drop the document preamble.

Inline: `$f(x) = x^2$`

Display:
```
$$\lim_{h \to 0} \frac{f(x+h)-f(x)}{h}$$
```

### Relevance tags (Precalc)
```markdown
Find the domain of a function. [DC]{.tag-dc}
Evaluate composite functions. [AB]{.tag-ab} [BC]{.tag-bc}
Use regression to fit a model. [EXT]{.tag-ext}
```

### Concept box
```markdown
::: {.concept-box}
[**F.1**]{.concept-id} I can describe and analyze the behavior of a function.
[§2.1]{.concept-ref}
:::
```

### Callouts
```markdown
::: {.callout-tip}
## Tip title
Content here.
:::
```
Types: `callout-note` · `callout-tip` · `callout-warning` · `callout-important`

### Adding a new page
1. Create the `.qmd` file in the right folder
2. Add it to `_quarto.yml` under the correct sidebar section
3. `quarto render && git commit -am "add page" && git push`

### Adding a new module to College Algebra
1. Create `college-algebra/modules/08-new-topic/index.qmd`
2. In `_quarto.yml`, under `- id: college-algebra`, add:
   ```yaml
   - section: "8 · New Topic"
     contents:
       - college-algebra/modules/08-new-topic/index.qmd
   ```
3. Render and push.

---

## Publishing Changes

```bash
quarto render
git add docs/
git commit -am "describe what changed"
git push
```

GitHub Pages rebuilds automatically. Changes are live within ~60 seconds.

---

## Linking from Schoology

Post a single **External Tool / Web Link** item in each Schoology course:

| Schoology Course | Link |
|-----------------|------|
| Honors Precalculus | `https://YOUR-USERNAME.github.io/math-courses/honors-precalc/` |
| College Algebra | `https://YOUR-USERNAME.github.io/math-courses/college-algebra/` |
| Math Club | `https://YOUR-USERNAME.github.io/math-courses/math-club/` |

Students bookmark the URL. Schoology stays for grades and submissions only.
