# Paper Lily — conventions in the 10 shipped translations vs EN

Date: 2026-12-16. Analysis only — no APK built, staged Indonesian not modified.

## Sources and method

- Input: `project3/build/v19/lang-extract/translation_{bg,ja,pl,pt_BR,pt_PT,ru,uk,vi,zh_CN,zh_TW}/**/*.po`.
- EN source = the `msgid` in every `.po` (there is no full `en` pack in
  `lang-extract`; `translation-id-test/en_pack_src/.../locale/en` has only
  4 files). Entries were matched across languages by exact `msgid`, not by
  index, because the packs are not all the same source version (below).
- "Identical" = `msgstr` byte-identical to EN `msgid`. Transliteration into
  Cyrillic/kana/hanzi therefore counts as *not* identical even when the name
  itself is kept — this is flagged where it matters.
- Item-name sample: name entries of `items_ch1.po` (120: `items.name.*`
  contexts plus the short non-sentence entries, incl. `Temp. Rainbow Potion`)
  and `items_prologue.po` (24). Other samples are exact-string searches over
  all files, deduplicated by EN string.

### Coverage / version split (read every count against this)

| Lang | .po files | Entries | Empty | Identical to EN | Notes |
|---|---:|---:|---:|---:|---|
| bg | 143 | 7,986 | 1 | 58 (0.7%) | older source |
| ja | 143 | 8,872 | 13 | 24 (0.3%) | current source (= ID scope) |
| pl | 144 | 8,006 | 2 | 226 (2.8%) | older; extra `events_Ch1_Forest_Lakeside_2 .po` (note space) |
| pt_BR | 114 | 6,436 | 0 | 281 (4.4%) | older, **Chapter 1 only** (`pt_BR_ch01`, no Prologue) |
| pt_PT | 114 | 6,436 | 1 | 238 (3.7%) | older, Chapter 1 only |
| ru | 114 | 7,125 | 1 | 207 (2.9%) | current Ch1, no Prologue |
| uk | 143 | 7,986 | 0 | 88 (1.1%) | older source |
| vi | 143 | 8,872 | 0 | 404 (4.6%) | current source |
| zh_CN | 114 | 7,125 | 0 | 209 (2.9%) | current Ch1, no Prologue |
| zh_TW | 143 | 7,986 | 0 | 103 (1.3%) | older source |

So "absent" below usually means the Prologue files are not in that pack
(pt_BR, pt_PT, ru, zh_CN), not that the translator skipped the line.
Older-source packs (bg/pl/pt/uk/zh_TW) also miss ~886 newer entries and have
no `msgctxt` in items files.

## 1. Item names — translated, essentially without exception

| Lang | Ch1 names present | Identical | Prologue names present | Identical |
|---|---:|---:|---:|---:|
| bg | 111/120 | 1 (`_____`) | 20/24 | 0 |
| ja | 120/120 | 1 (`_____`) | 24/24 | 0 |
| pl | 111/120 | 0 (`_____`→`___`) | 20/24 | 0 |
| pt_BR | 111/120 | 3 (`_____`, `Jar of Blue Paint`, `Lock Pick`) | — | — |
| pt_PT | 111/120 | 2 (`_____`, `Lock Pick`) | — | — |
| ru | 120/120 | 1 (`_____`) | — | — |
| uk | 111/120 | 1 (`_____`) | 20/24 | 0 |
| vi | 120/120 | 7 (`Rune`×5, `AC Adapter`, `_____`) | 24/24 | 0 |
| zh_CN | 120/120 | 1 (`_____`) | — | — |
| zh_TW | 111/120 | 1 (`_____`) | 20/24 | 0 |

Examples: `Cellphone` → Клетъчен телефон / 携帯電話 / Komórka / Celular /
Telemóvel / Сотовый телефон / Телефон / Điện thoại di động / 电话 / 手機.
`Red Ribbon`, `Scissors`, `Dusty Hairpin`, `Fuse (5)` likewise translated in
every pack that has them. Even quasi-proper/technical names are localised:
`AC Adapter` kept only by vi; `To-Do List` kept by nobody (ja `ToDoリスト` is
the closest); `Rune` is transliterated/adapted (Рун/ルーン/Runa/符文石) except
vi, which keeps `Rune`.

**Implication for ID:** keeping item names in original English (Aru's decision,
per GUIDE/CHANGELOG) is the opposite of all 10 shipped conventions — it is a
deliberate house rule, not something any existing translation does. Worth
knowing, not necessarily worth changing.

## 2. Human vs descriptive names (`characters.po`, 27 entries)

Sample: 14 human names (Alba, Annie, Aoi, Hiro, Kat, Kett, Kozmo, Lacie,
Milion, Saki, Juli, Kaya, Rune, Sai) and 11 descriptive nameplates
(Mother?, Bunny, Cashier, Yellow/White Moth, Girl A/B, Spider, Caterpillar,
Miss Knives, Shadow Girl); `???`×2 excluded.

| Lang | Human names byte-identical | Human-name treatment | Descriptive identical |
|---|---:|---|---:|
| bg | 0/14 | Cyrillic transliteration (Ласи, Кат) | 0/11 |
| ja | 0/14 | katakana (レイシー, キャット) | 0/11 |
| pl | 14/14 | kept in Latin script | 1/11 (`Miss Knives`) |
| pt_BR | 14/14 | kept | 1/11 (`Spider`) |
| pt_PT | 14/14 | kept | 0/11 |
| ru | 0/14 | Cyrillic transliteration (Лэйси, Кэт) | 0/11 |
| uk | 0/14 | Cyrillic transliteration (Лейсі, Кет) | 0/11 |
| vi | 14/14 | kept | 0/11 |
| zh_CN | 0/14 | hanzi transcription (莱西, 凯特); Aoi→青, Rune→符文 (meaning) | 0/11 |
| zh_TW | 0/14 | hanzi transcription (萊西, 凱特); Aoi→葵, Hiro→廣人, Rune→符石 | 0/11 |

- Human names are never *translated for meaning* — Latin-script packs keep
  them, other scripts transcribe the sound. (zh Aoi/Rune are the only
  meaning-based exceptions.)
- Descriptive nameplates are translated in 108/110 present cases:
  `Shadow Girl` → Момиче в сянка / 影の少女 / Cienista Dziewczyna / Garota
  Sombria / Menina Sombra / Теневая девочка / Тіньова дівчинка / Cô gái Bóng /
  影子少女 / 影子女孩; `Bunny`, `Cashier`, moths, `Girl A/B`, `Mother?`
  likewise in all 10 (ru/uk even reinterpret Cashier as Бариста "barista").
- `Miss Knives` is translated by 9/10 — only pl keeps it. Others translate
  the "knives" part and localise the title: Мис Найвс (transliterated),
  ミス・ナイヴズ, Senhorita Knives (title only), Srta. Facas, Мадам Нож,
  Пані Ніж, Chị Dao, 莉刃小姐, 刀子小姐.

**Implication for ID:** human-names-original + descriptive-translated matches
the universal convention. Keeping `Miss Knives` untranslated matches only pl.

## 3. Written text: THIEF / DIE / documents

| EN | Present in | Fully translated | Kept EN (+gloss) |
|---|---:|---|---|
| `A chalkboard. The word "THIEF" is written on it.` | 6 (Prologue packs) | 4 — bg "КРАДЕЦ", pl "złodziejka", uk "КРАДІЙКА", zh_TW "小偷" | ja `THIEF(泥棒)`, vi `THIEF` |
| `It spelled "DIE"!!-` (Wiji board) | 6 | 4 — bg "УМРИ", pl "UMRZYJ", uk "ПОМРІТЬ", zh_TW "去死" | ja `DIE(死ね)`, vi `DIE` |
| `DIE.` (standalone) | 10 | 10/10 (УМРИ / 死ね / GIŃ / MORRA / MORRE / CHẾT ĐI / 去死吧 …) | — |
| `${img:stamp_council} MEETING 221 NOTES` | 10 | 10/10, caps kept, placeholder kept | — |
| `MEETING 176 NOTES` | 6 | 6/6 | — |
| Fragmented document `______val of souls from_____avel…` | 6 | 5 rebuild a fragmented target text (bg/ja/uk/vi/zh_TW) | pl keeps EN fragments, translates the rest |
| `It says "Wiji Game Board - for 2 to 4 players…"` | 6 | descriptive part translated 6/6; "Wiji" kept/transliterated 5/6 (zh_TW 通靈遊戲盤) | vi keeps `Wiji Game Board` whole |
| Brand/shade in descriptions: `"Crimson Passion"` | 10 | 8/10 | pt_PT, vi keep |
| `"Harmless Snack"` (×2) | 10 | 10/10 (incl. vi `Snack Vô hại`) | — |
| `"Stone Curse - Lifting ritual"` (book/notes title) | 10 | 10/10 | — |

**Implication for ID:** translating in-world written text is the majority
convention even where the fiction says it is physically written/spelled
(THIEF→PENCURI aligns with 4/6; document headings 10/10). Keeping `DIE`
because the board spells English letters aligns with ja (with gloss) and vi
only — defensible on visual grounds, but it is the minority choice. The
fragmented lore document is *not* kept verbatim by most packs: 5/6 invent an
equivalent fragmented text in the target language.

## 4. Profanity: bitch / shit / piss

EN occurrences (deduplicated): `bitch` 3 (1 Ch1 + 2 Prologue), `shit` 11
(all Ch1), `piss` 1 (Prologue). Present counts: bitch — bg/ja/pl/uk/vi/zh_TW 3,
pt_BR/pt_PT/ru/zh_CN 1; shit — 11 in all 10; piss — 1 in the 6 Prologue packs.
Bonus: `ass` 1, `FUCK` 1.

No pack censors systematically; strength is re-calibrated per language and
per line, not word-for-word:

- **Keep strong / literal:** pl (`suka`, `gówno`, `kurwa`, `Co. Do. CHUJA.`),
  pt_BR/pt_PT (`vadia`, `merda` in most shit lines, `QUE PORRA É ESSA`),
  ru (сука, херня/пиздец, `...Ёбаный в рот...` — if anything stronger),
  uk (стерва/курва, лайно), bg for bitch (кучка) but softens shit to
  глупост/гадост/каша ("nonsense/filth/mess").
- **Soften into insult-without-swearword:** ja (bitch → 嫌な奴/最ッ低, piss off
  → さっさとどっか行って, FUCK → 何。なの。よ。; but クソ kept for several
  shit lines), vi (bitch → khó ở "hard to be around", shit mostly → trò/đồ
  quỷ/chết tiệt; but `Cái. ĐÉO. Gì. Đây.` for FUCK is strong), zh_CN/zh_TW
  (bitch → 贱人/婊/討人厭, shit → 鬼東西/蠢事/好事, occasional 妈的/幹).
- `Piss off, Kat` is rendered as a plain "get lost" in all 6 present packs
  (Разкарай се / どっか行って / Odwal się / гуляй лісом / cút luôn đi / 快滾) —
  nobody uses a urine-derived swear.
- Idiomatic shit ("No shit", "funniest shit", "doing shit for free") is
  usually de-sweared or replaced by a local idiom (ru Бля… / дуракам везёт
  style substitutions), while referential shit ("piece of shit", "that shit")
  keeps a strong noun in pl/pt/ru/uk.

**Implication for ID:** mixed softening (strong where it is a direct insult,
softer where idiomatic) is exactly what most packs do; there is no
"match every swearword 1:1" convention to violate. `Piss off` → "Pergi sana"
matches 6/6 in spirit.

## 5. Puns and idioms

Sampled: `Cold Kat Feet`, `Party Wipe`, `What's At Stake`, `Become Snack`,
`Part of Your World`, `Snip snip`, `don't chicken out`, `I'll be out of your
hair now!`, `Roses are red / Violets are probably violet`, `Tip top shape.`,
`One Eternity Later...`, `a shiny` (×5), `breaking my immersion`,
`idiots don't die!`.

- **Recreate a local joke/idiom where one exists:** ja Cold Kat Feet →
  鳴く猫は鼠を取らず (cat proverb, keeps cat), vi → Nhát Meo ("scaredy-cat"
  pun), pl/uk → "Kat's cowardice/scared Kat" (meaning, pun dropped);
  `chicken out` kept literally only by bg (не бъди пиле), others use plain
  "don't be scared/run away"; `out of your hair` pun kept only by pl
  (Zostawię już twoje włosy w spokoju) and partly bg, dropped by ja/uk/vi/zh_TW;
  `idiots don't die` → ru/uk substitute local proverb дуракам везёт /
  дурням щастить ("fools are lucky"), others translate literally.
- **Gaming terms naturalised:** `Party Wipe` → パーティー全滅 / Grupowa
  masakra / Групове вбивство / Sạch Bọn / 團滅 (bg Парти изтрийте is a
  mistranslation); `a shiny` → キラキラ / błyskotka / блестяшка / сяйка /
  sáng bóng / 亮晶晶 — a cute local noun in most packs; `immersion` →
  calque in pt/ru/zh (imersão/погружение/沉浸感), paraphrase in ja/pl/vi.
- **Titles/poem:** `Roses are red…` translated literally 6/6, violet
  flower/colour wordplay survives only where the language allows (pl fiołki/
  fioletowe, uk фіалкові фіалки); rhyme not preserved anywhere.
  `One Eternity Later...` literal 10/10. `Tip top shape.` → local idiom
  (絶好調 / Всё чётко / đỉnh của chóp), bg calques it (Тип топ форма).
  `What's At Stake` stake-pun: kept as "stake/wager" in bg/pl/pt, turned
  into literal pole/stake in ja/zh_TW, replaced in ru/uk/vi.

**Implication for ID:** losing a pun and keeping the meaning is the norm;
recreating one is a bonus (ja/vi on Cold Kat Feet). Nobody leaves puns in
English.

## 6. Dead End titles (19: 1-2…1-13 + K2…K8)

| Lang | Present | `Dead End` prefix | Subtitle |
|---|---:|---|---|
| bg | 19 | translated, inconsistently (Безизходица / Задънена улица / Задънен Край) | translated |
| ja | 19 | **kept `Dead End`** | translated |
| pl | 19 | Złe Zakończenie (Ch1) / Ślepa uliczka (K) | translated |
| pt_BR | 12 | Beco sem saída | translated |
| pt_PT | 12 | Final de Morte | translated |
| ru | 12 | Тупик | translated |
| uk | 19 | Глухий кут | translated |
| vi | 19 | Kết Đứt | translated |
| zh_CN | 12 | 死亡结局 | translated |
| zh_TW | 19 | 死路 (2 titles also append the EN in parentheses) | translated |

9/10 translate the prefix itself (literal "dead end/blind alley" in
bg/pl-K/pt_BR/ru/uk/zh_TW; "bad/death ending" in pl-Ch1/pt_PT/vi/zh_CN);
ja alone keeps `Dead End` as a system label. Subtitles are translated 19/19
everywhere present, often freely (ru 1-11 → "20,000 leagues under water").

**Implication for ID:** `Jalan Buntu` + translated subtitle aligns with 9/10.

## 7. Ponytail (5 EN strings, 6 Prologue packs)

| EN | bg | ja | pl | uk | vi | zh_TW |
|---|---|---|---|---|---|---|
| `Come on Ponytail, don't chicken out…` | конска опашчице ("little horse-tail") | ポニテちゃん (loanword + -chan) | Kucyku | хвостата | tóc đuôi ngựa | 馬尾女 |
| `You have a ponytail, don't you?` | опашка | ポニーテール | kucyka | хвостика | tóc đuôi ngựa | 馬尾 |
| `Ponytail's Notebook` | Бележник на Понитейл (transliterated name!) | ポニテのノート | Notatnik kucyka | Зошит хвостатої | Vở của Tóc đuôi ngựa | 馬尾女的筆記本 |
| `Ponytail Girl` | Момиче с конска опашка | ポニーテールの少女 | Dziewczyna z Kucykiem | Дівчина з хвостиком | Bạn nữ Tóc đuôi ngựa | 綁著馬尾的女孩 |

All 6 translate the nickname descriptively from their own word for the
hairstyle, and use the same word for nickname and hairstyle so the joke
connects. Nobody keeps English `Ponytail` (ja ポニテ is a naturalised
loanword, the normal Japanese word). bg is the one inconsistency:
transliterated Понитейл in the notebook title vs translated elsewhere.

**Implication for ID:** a `kuncir kuda`-based nickname (as in batch11
`Gadis Berkuncir Kuda`) matches 6/6; keeping the loanword `Ponytail`
everywhere is consistent within ID but matches no shipped pack. Either way,
nickname = hairstyle word is the invariant to preserve.

## 8. Place names: Daylight Gate / Locked Site

EN occurrences: `Daylight Gate` 11 strings, `Locked Site`/`locked site` 12
strings (signs, objectives, dialogue, item descriptions).

- **Daylight Gate: translated 10/10**, in dialogue, on signs, in objectives
  and in the Blue Sign description alike: Дневна порта (bg, with variant
  wordings) / デイライト・ゲート (ja transliteration) / Brama Światła
  Dziennego / Portão do Amanhecer / Portão da Luz do Dia / Дневные Врата /
  Світанкова Брама / Cổng Bạch Nhật / 曙光大门 / 日光大門. Only bg once adds
  the EN in parentheses: `Дневен портал (Daylight Gate)`.
- **Locked Site: translated 10/10**, capitalised as a proper name in most:
  Заключен обект / 封鎖区域 / (pl paraphrases it away as "through the
  forest" in every line) / Local Fechado–Bloqueado / Sítio Fechado–Trancado /
  Закрытая зона / Зачинена зона / Khu Bị khóa / 封锁区 / 封鎖區. pt_BR twice
  calques it as `site bloqueado` in dialogue vs `Local Bloqueado` in
  objectives — an internal inconsistency, not a convention.

**Implication for ID:** `Gerbang Siang Hari` / `Situs Terkunci` aligns with
10/10. Keeping either in English would match nobody.

## 9. UI loanwords (`core.po`, 152–153 entries)

Identical-to-EN in core.po: bg 1, ja 12, pl 22, pt_BR 25, pt_PT 23, ru 7,
uk 12, vi 30, zh_CN 13, zh_TW 15 — and almost all of those are proper
names/technical identifiers: `Kickstarter`, `OpenGL ES 2.x/3.x`, `WASD`,
`Xbox`, `DualShock 4`, `Switch Pro`, `Godot Engine`, `{0}: {1}`, `G-Sync`.

34-item loanword-candidate sample (OK, Auto, Keyboard, Controller, Website,
Kickstarter, SLOT {0}, Status, Log, Menu, Main Menu, Settings, Inventory,
Save, Load, Gallery, Credits, Extras, FPS Limit, V-Sync, Gamma, Renderer,
OpenGL ES 3.x, Xbox, DualShock 4, Switch Pro, WASD, SFX, BGM Volume,
Paper Lily Logo/OST, Godot Engine, Debug Room, Itch.io Page) — kept identical:
bg 0/34, ja 9, pl 14, pt_BR 17, pt_PT 13, ru 4, uk 7, vi 18, zh_CN 7,
zh_TW 8. Latin-script packs (pl/pt/vi) keep the most; bg transliterates
*everything* (even Xbox→Хбох, WASD→УЬЯА, OK→ОК).

- Universally translated (10/10): Keyboard, Controller, Settings, Inventory,
  Save, Load, Gallery, Main Menu, FPS Limit (FPS itself kept as an
  abbreviation in 8/10).
- Split: `Website` kept only pt_BR/vi (others: Уебсайт, ウェブサイト,
  Strona WWW, Sítio Web, Веб-сайт, Сайт, 网站, 網站); `Status` kept pl/pt_BR;
  `Log` kept only vi; `Menu` kept pl/pt/vi; `Credits`/`Extras` kept pt/vi;
  `V-Sync`/`Gamma`/`Renderer` kept mainly by pl/pt/vi; `SFX` kept only pt_PT.
- `Paper Lily` in credits strings: kept as the title in 9/10 (bg translates
  it: Хартиена Лилия; zh_CN 《纸百合》), with Logo/OST translated around it.

**Implication for ID:** keeping standard UI loanwords (Keyboard, Status, Log,
Menu, Renderer, Gamma, V-Sync, SLOT, SFX) puts ID at the vi/pt end of the
spectrum — well within shipped practice. `Website`→`Situs Web` also has
direct precedent (pt_PT Sítio Web, pl Strona WWW); keeping `Website` would
match pt_BR/vi. Either is defensible; no pack is "wrong" here.

## Conclusion table

| Category | Shipped convention (of packs that have the text) | Staged ID choice | Verdict |
|---|---|---|---|
| Item names | Translated ~99% (only `_____`, vi `Rune`/`AC Adapter`, pt `Lock Pick` kept) | Kept original English | **Against 10/10** — deliberate Aru rule |
| Human names | Kept (Latin) / transcribed (other scripts), never meaning-translated | Kept original | Matches |
| Descriptive nameplates | Translated 108/110 | Translated | Matches |
| `Miss Knives` | Translated 9/10 (pl keeps) | Kept | Minority (1/10) |
| Written THIEF | Translated 4/6, ja gloss, vi keeps | `PENCURI` | Matches majority |
| Spelled DIE | Translated 4/6, ja gloss, vi keeps | Kept `DIE` | Minority, visual justification |
| Documents/headings | Translated 10/10; fragmented doc rebuilt 5/6 | Translated; fragment kept verbatim | Matches; fragment is minority |
| Profanity | Re-calibrated per line; idiomatic softened, direct insult often strong; `piss off` plain 6/6 | Mixed softening | Matches |
| Puns/idioms | Meaning kept, pun recreated only if local equivalent exists; never left in EN | Meaning kept, pun dropped | Matches |
| Dead End titles | Prefix translated 9/10 (ja keeps), subtitles 19/19 | `Jalan Buntu` + translated subtitle | Matches |
| Ponytail nickname | Descriptive local word, = hairstyle word, 6/6 | `Ponytail` loanword (batch11: `Gadis Berkuncir Kuda`) | Loanword matches 0/6; kuncir version matches |
| Daylight Gate | Translated 10/10 incl. signs/objectives | `Gerbang Siang Hari` | Matches |
| Locked Site | Translated 10/10 (pl paraphrases) | `Situs Terkunci` | Matches |
| UI loanwords | Proper/technical kept; common UI translated except pl/pt/vi keep many | Loanwords kept, `Situs Web` | Within spectrum (vi/pt end) |

Bottom line: the staged Indonesian follows the shipped translations'
conventions in almost every category. The two real outliers are both
conscious house rules rather than oversights — item names in original
English (no shipped pack does this) and, to a lesser extent, `Miss Knives`
and the `Ponytail` loanword. If Aru ever wants ID to "look like" the other
10 languages, item names are the one big lever; everything else is already
in line.
