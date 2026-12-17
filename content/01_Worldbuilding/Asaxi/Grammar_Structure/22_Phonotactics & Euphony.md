---
title: 22_Phonotactics & Euphony
tags:
  - Asaxi
  - language
  - grammar
  - grammar_concept
---
Navigation:
- [[00_Structural Sets in Asaxi| Back to Structural Sets in Asaxi]]
 
- - - 
## Grammatical Concept: Flow and Constraints

Asaxi places a high priority on **Euphony** (pleasant sound flow). The language strictly regulates how sounds connect, utilizing a system of **Epenthetic Bridges** which serve various purposes. Specific **Phonotactic Constraints** on what sounds may coexist are also outlined in this note. Various pronunciation nuances are also detailed below.

---

## Infixes in Asaxi

Bridges in Asaxi may serve a grammatical purpose or simply be inserted to avoid hiatus when specific grammatical particles fuse together. In other cases, they may or may not be necessary—some nouns exhibit vowel hiatus or even doubled vowels while others get the bridge.

### A. The Strict Morphological Rule (`-n-`)

**Mandatory** when converting a Noun ending in a vowel into a Derived Verb.

- **Rule:** `[Root-V]` + **n** + `ů`.
- **Example:** `shěso` + `ů` → **shěsonů** (To read).

### B. Common Lexical Bridges (`-w-` / `-x-`)

**Locatives** and **verb roots** create mandatory bridges when fusing with other elements.

- **The `-w-` Bridge:** used in Locative Stacking (`vawo`) and Ga-Compounds (`gamaowo`).
- **The `-x-` Bridge:** 
	- used before Verb Roots fused with other elements (`zèxijo`).
	  Note: This rule does NOT apply to verbs derived from nouns (`paaxanů`).
	- used in ga noun

### C. I- and W- Coalescence (-x- Bridge Exception)

A specific exception to the rule exists for **Verb Roots starting with `i`** (e.g., `ijo`, `ijù`). 
> When a **Prefix** ending in vowels: "a", "e", "o", or "è" attaches to an `i-` verb, the vowels coalesce into a diphthong.

- **Rule:** `[Prefix-V]` + `[Root-i]` → **\[Diphthong\]**
- **Example:** `zè` + `ijù` → **zëjù** (Said).
- **Example:** `no` + `ijo` → **nőjo** (There-see).
  
For prefixes ending in "u", "a", or "o":
> If the following consonant starts with `w`, the prefix vowel coalesces into a diphthong.

**Poetic & Formal Exception:** While coalescence is the standard rule for natural speech, the full bridge form (`-x-`) may be preserved in **poetry**, **song**, or **high-formal register** to maintain syllable count or meter.

- _Standard:_ **zëjo** (2 syllables).
- _Poetic:_ **zèxijo** (3 syllables).

**Constraint (Word Boundary):** This rule applies **only** to prefixes (bound morphemes) within the verbal complex. It does **not** apply across word boundaries between separate parts of speech.

- **Example:** to jo ijo. ("It sees.")
    - _Analysis:_ `jo` (Pronoun "It") ends in `o`. `ijo` (Verb "See") starts with `i`.
    - _Result:_ **No Coalescence.** They remain separate words: `jo ijo`. (NOT _jőjo_).

---

## Consonant Mutation & Elision

### A. H-Deletion (`h` Stability)

The glottal fricative `/h/` is weak.

- **Deletion Rule:** If `h` follows a **Consonant** or a **Diphthong**, it is deleted.
    - **Rule** `V (diphthong) OR C` + `hè` → **è**.
    - e.g. `mmbănů` + `hè` → **mmbănůè**
- **Retention Rule:** If `h` follows a **Pure Vowel**, it remains.
    - `dao` + `hè` → **daohè**.

### B. H-Fortition / Assimilation

If a syllable containing the voiced fricative **x** (/ɦ/) is followed by **h**, the `h` changes into **x**.

- **Rule:** `...xV` + `hV...` → `...xVxV...`
- **Example:** `ná` + `xă` + `hù`... → náxăxù...

---

## Syllabic Nasals (Nuclei)

The geminated/syllabic nasals **mm**, **nn**, and **nŋ** function phonotactically as **Vowels** (Nuclei).

- **Status:** They occupy the V-slot in a syllable (CV).
- **Assimilation:**
    - `nn` becomes **mm** before Bilabials (`p, b`).
    - `nn` becomes **nŋ** before Velars (`k, g`).
- **Coda Tolerance:**
    - Syllabic nasals **cannot** support plosive codas (`p, t, k, b, d, g`) at the end of a word.
    - _Invalid:_ `kammb`, `kanŋg`.
    - _Valid:_ `kammba`, `kanŋga` (Must be followed by a vowel to break the cluster).

## Other Pronunciation Quirks

### A. Doubled Vowel Length

In cases where identical vowels appear consecutively (such as the double 'o' in _toonă_), the following pronunciation rule applies:

- **Vowel Duration:** Doubled vowels are not shortened or merged into a single short vowel. They must be pronounced for the **length of two full syllables**.
- **Execution:** This can be realized as a slight re-articulation to ensure the two-beat timing is preserved.

### The Final Diphthongs

When the diphthongs appear at the end of a phrase or word (common in imperatives), it changes from a diphthong to a pure vowel in pronunciation. This is particular to certain accents and as such isn't reflected in the main phonetic chart from the note [[00_Phonemes of the Asaxi Language|00_Phonemes of the Asaxi Language]].

- **shivënwë** → /ɕi.veɪnweː/
- **pjoŕů** → /pʲoɾʊ/

---

## Phonotactic Constraints

### A. Forbidden Codas & The Verbal Coda Set

- **Plosives (`p, t, k, b, d, g`):** Generally forbidden at the end of a word.
    - _Restriction:_ This prohibition extends to clusters involving Syllabic Nasals (e.g., `kammb` is forbidden).
- **Complex Clusters:** Clusters like `lv` or `lm` cannot end a word (e.g., `ilv` is invalid; `ilva` is valid).
- **Legal Verbal Coda Consonants (`ŕ, n, l, m`):** In verb endings and verbal coda allomorphy ([[66_Verbal Politeness & Coda Variation]]), **only** the four single sonorants **`ŕ` (/ɾ/), `n` (/n/), `l` (/l/), and `m` (/m/)** are legal coda consonants. Plosives, fricatives, affricates, `r` (/ɹ/), `ŋ`, and `'` may not close an inflected verb ending.
- **Heterosyllabic Inflectional Boundaries (`VC.CV`):** Word-final complex clusters remain forbidden, whereas heterosyllabic `C₁.C₂` sequences across verbal inflectional boundaries are permitted:
    - **`-m.ni-` (`/m.ɲi/`):** In the polite suffix `[[Z_-mnida (particle)|-mnida]]`, verbal coda `-m` closes the preceding syllable before onset `ni-` without place assimilation (`shěsonùm.nida`).
    - **`-l.C-` (`/l.C/`):** Prefix-final `-l` in `[[sáŕùl- (particle)|sáŕùl-]]` cleanly closes `ŕùl` before any consonant-initial verb stem (`sáŕùl.shěsonùmnida`, geminating to `/lː/` before `l-` stems), and resyllabifies as an onset before vowel-initial stems (`sá.ŕù.lů.mni.da`, `sá.ŕù.li.jom.ni.da`).

### B. Liquid Constraints (`r` / `l`)

- **The `l` Rule:** The liquid `l` must be adjacent to **Pure Vowels** (`a, á, e, è, i, o, ù` — excluding `ý` and falling diphthongs) only.
    - _Permitted codas:_ Post-vocalic `l` is licensed after any non-`ý` pure vowel, including `-ùl` (`shěsonùl`, `[[sáŕùl- (particle)|sáŕùl-]]`), `-ál` (`vivál`, `jál`), and `-èl` (`cèl`) alongside `-al, -el, -il, -ol`.
    - _Invalid:_ `ýl` (i.e. `l` **after** `ý`) and `*ůl, *ăl, *ål, *ël, *ỏl, *ől` (i.e. `l` **after** a falling diphthong; verbs with those endings monophthongize before `-l`). An onset `l` **before** an impure vowel is permitted — see the Constraint below (`lýshko` OK).
    - _Constraint:_ `l` may appear at the onset of a syllable with impure vowels, but may not _follow_ `ý` or a falling diphthong (e.g., `lýshko` OK; `lýlo` NO).
- **The `r` Rule:**
    - **Rarity:** `r` is exceedingly rare.
    - **Permitted Clusters:** Only allowed after `ch`, `jh`, `k`, `f`, `p`. (Forbidden: `tr`, `dr`, `sr`, `gr`).
    - **Vowel Restriction:** `r` may **never** be followed by `i`.
        - _Sole Exception:_ **fri** (Valid).
    - **Glide Restriction:** `r` never appears with glides (`w, j`).
    - **Onset after a syllabic nasal (by design):** `r` (/ɹ/) is licensed as a plain syllable **onset** immediately after a syllabic-nasal nucleus (`mm`, `nn`) — as in *mmrå-* ("meow", mimetic; see [[mmråshá (noun)|mmråshá]]). The nasal is its own syllable, so this is an onset, not a forbidden cluster.

### C. Pre-Coda Diphthong Monophthongization & Root-Final Resolution (Verbs)

Asaxi prohibits superheavy falling-diphthong + coda (`*VV̯C`) rhymes in verb endings. When a verb ending in a falling diphthong takes one of the legal verbal codas `{ŕ, n, l, m}` (including `[[Z_-mnida (particle)|-mnida]]`), the diphthong loses its off-glide to its pure-vowel nucleus ([[66_Verbal Politeness & Coda Variation]]):

- **`ů` (`/uu̯/`) → `ù` (`/ɯ/`):** `shěsonů` → `shěsonùŕ, -ùn, -ùl, -ùm, -ùmnida`
- **`ă` (`/aɪ/`) → `a` (`/a/`):** `xogă` → `xogaŕ, -n, -l, -m, -mnida`
- **`å` (`/au̯/`) → `á` (`/ɑ/`):** `jå` → `jáŕ, -n, -l, -m, -mnida`
- **`ë` (`/eɪ/`) → `e` (`/e/`):** `dåmë` → `dåmeŕ, -n, -l, -m, -mnida`
- **`ỏ` (`/ou̯/`), `ő` (`/oɪ/`) → `o` (`/o/`):** `xowỏ` → `xowoŕ...`; `cő` → `coŕ...`

Under the same verbal coda constraint:
- **Glottal-final roots (`-'`):** The glottal stop elides before `{ŕ, n, l, m}` (`tomo'` → `tomoŕ, -n, -l, -m, -mnida`).
- **Syllabic-nasal roots (`-mm, -nn, -nŋ`):** Because a syllabic nasal occupies a vowel nucleus, it resolves to a single nasal onset plus epenthetic **`-ù-`** (`/ɯ/`) before `{ŕ, n, l, m}` (`memm` → `memùŕ, -ùn, -ùl, -ùm, -ùmnida`).

## Special Phenomena

### A. The Glottal Stop (`'`)

A distinct consonant (/ʔ/). Orthographically significant.

- **Interaction with `h-` Suffixes (Glottal Elision):** When a word ending in a glottal stop meets a suffix starting with **h**, the glottal stop is deleted.
    - `chěcho'` + `hè` → **chěchohè** (Close it!).
- **Interaction with Particles (Boundary Elision):** If a word ending in a glottal stop is followed immediately by a **Particle** or **Connector** (even if it starts with a consonant), the glottal stop is dropped to maintain flow.
    - **Rule:** `[Word-']` + `[Particle]` → `[Word] [Particle]`
    - **Example:** `tomo'` (Stop) + `kè` (Question) → tomo kè? ("Does it stop?").
    - _Note:_ This prevents the "stutter" of a glottal stop followed immediately by another consonant across a grammatical boundary.

### B. Vowel Devoicing

Vowels between voiceless consonants may devoice, creating syllabic fricatives.

- **Example:** `shěso` → **\[ʃ̩so\]**.

## Glide Formation (ů → w)

When **ů** meets a following vowel inside a compound, it weakens to the glide **w**, and the resulting vowel sequence resolves normally (e.g. coalescence of *a+i* → *ă*):

- **fů** + **ai** → **fwă** — as in **bafwai** (the left side, "painless flank") ← `ba-` + `fů` + `ai`.

This keeps the privative `fů-` available before vowel-initial roots without hiatus.

## Haplology in Derivation

When derivation or compounding would place **identical morae** side by side (true repetition of the same CV unit, as in reduplicated roots), the repetition is **reduced to a single mora** in the derived term. The etymology is unaffected — the full root remains the source.

- **vivi** (life) + **gavi** (goodness) → **vigavi** (health), not *vivigavi*.
- **ŕoŕo** (water) + **-no** (thing) → **ŕono** (beverage), not *ŕoŕono*.
- **vivi** (grass) + **go** (rock) → **vigo** (grain).

**Exceptions:**

- **Grammatical reduplication is immune:** the reciprocal frame `X-ni-X` (*gőnigő*, *daonidao*) and emphatic doubling keep their repetition — it carries meaning.
- **Non-identical morae are not reduced:** *ỏbỏ* + *-ŕo* → *ỏbỏŕo* (bed) stands, because *ỏ* and *bỏ* are different morae.

## Particle Contraction (Rapid Speech)

In casual or rapid speech, disyllabic compound particles often undergo **Vowel Elision**, where the first vowel is dropped to create a consonant cluster. This is permissible only if the resulting cluster follows Asaxi phonotactic constraints.

**Marking:** Contracted forms are written with an apostrophe (`'`) to indicate the missing vowel.

### Common Contractions

| Original | Meaning        | Contraction | IPA     |
| -------- | -------------- | ----------- | ------- |
| **sèwo** | Because        | **s'wo**    | /sʷo/   |
| **sèni** | So / Therefore | **s'ni**    | /sni/   |
| **panå** | Not yet        | **p'nå**    | /pnau̯/ |
| **nanå** | Often          | **n'nå**    | /n:au̯/ |
| **hùnå** | Already        | **h'nå**    | /hnau̯/ |
| **vanå** | Still          | **v'nå**    | /vnau̯/ |
**Usage Note:** These contractions are **optional** and register-dependent (Casual/Fast). In formal writing or poetry, the full form is preferred for clarity and meter.

---

## Vowel Co-occurrence & the Warm/Cold System (No Vowel Harmony)

Asaxi has **no vowel harmony**. Vowels do not assimilate in backness, rounding, or tenseness across a word, and there is **no harmonic domain**.

- **Roots may freely mix vowel qualities.** Bright and dark vowels co-occur without repair: **hùso** (ù+o), **vèno** (è+o), **cùgo**, **cőcő**, **dåmëno**. Roughly a quarter of roots are "disharmonic" in this sense — and that is normal, not an error.
- **Affix vowels are invariant.** Suffixes and prefixes keep a fixed vowel regardless of the root: creature **-shá**, place **-ŕo**, thing **-no**, verbaliser **-ů**, plural **-a**, **ga-**, **fů-**, and all tense/locative prefixes never alternate to "match" the stem.
- **The warm/cold alternation is morphological concord, not harmony.** The only vowel-alternating morphemes (adjective **-nă/-nýj**, determiner **onă/onýj**, **ponă/ponýj**, degree **nă-/nýj-**) agree with the head noun's **grammatical class** ([[00_Noun Classification (Gender) in Asaxi]]), which is fixed by meaning — not by the stem's vowels (**ihjo** "bone" is all-bright yet selects cold **-nýj**).
- **The warm/cold *vowel lean* is sound symbolism.** A cold word may lean to `ý/è/ù/ě` and a warm word to `a/i/e/o`, but this is an **optional phonaesthetic tendency**, never a constraint that repairs or blocks anything.
- **A mild same-vowel preference shapes *new* roots.** Coiners lean toward one repeated vowel-colour (`gogo`, `ŕoŕo`, `mimi`, `vivi`, `cőcő`) — the reduplicative aesthetic generalised — but this is a creation tendency, not a synchronic constraint; existing and borrowed roots need not obey it.
- **The real vowel processes** are hiatus/prosody, not harmony: coalescence (`ga+i -> gă`, `zè+ijù -> zëjù`), glide formation (`ů -> w`), haplology, and the phrase-final backing **/a/ -> [ɑ]** ([[61_Prosody, Stress & Intonation]]).

> This is noun-class concord rather than technical vowel harmony; see [[00_Noun Classification (Gender) in Asaxi]].

## Back-vowel + `aa` Dissimilation

When **any vowel other than a plain `a`** is immediately followed by two `a` nuclei, the **penultimate `a` raises to `á`** (spelling and speech): `no`+`maka` → **nomáka**, `cù`+`maka` → **cùmáka**, `chỏ`+`maka` → **chỏmáka**. More: `ŕă`+`maka` → **ŕămáka**, `táka`+`kam` → **tákákam**. A euphonic dissimilation that breaks the `…V-a-a` monotony.
