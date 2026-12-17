# Paper Lily — Deep Story Comprehension Verification

Date: 2026-12-16. Audit only; no project files modified.

## Scope, method, limits

Source restricted to the 143 staged Indonesian files under
`~/workspace/game-porting/paper-lily/translation-full-id/staged/definitions/locale/id/*.po`
(msgid English, msgstr Indonesian; quotations below are Indonesian msgstr, markup omitted).
No external sources, no prior summaries relied on.

Limits that apply to every answer:

- Most .po entries carry no speaker metadata; attribution is from dialogue context, names inside
  lines, file location, and occasional `msgctxt` speaker IDs. Uncertain attribution is flagged.
- .po files contain no event triggers, flags, timers, item requirements, visuals, or exact play
  order. Chronology is reconstructed from file names, `objectives_ch1.po`, `save.po`, and dialogue
  continuity. Optional branches and alternate endings are identified as such.
- A character's statement being "confirmed" means the text states it; the character may still be
  mistaken or deceptive. Connections between scenes are labelled interpretation.
- The Prologue protagonist evidenced by the text is Kat, not Lacie: no story mention of Lacie was
  found in Prologue files (e.g. `events_Prologue_Global.po`: "Maaf, Kat, tapi kami tidak mendaftar
  untuk ini"; `prologue.po`: "Akhir Sejati K1 - Rasa Penasaran Membunuh Kat"). Lacie's evidenced
  arc begins in Chapter 1. Chapter 1 is explicitly incomplete: `ch1.po` has "Sampai jumpa di
  Bab 2!" and "Akhir Sejati 1-1 - Melawan Segala Rintangan", plus dead ends "Jalan Buntu 1-2"
  through "Jalan Buntu 1-13" (mostly `events_Ch1_Global.po`).

---

## Q1. Lacie's complete character arc, beginning to ending

### 1. Before the ritual: isolation, self-blame, a "before I die" list

Confirmed: Lacie has been isolated since childhood; people react to her with fear, tension,
hatred, aggression, and she internalised this as being broken. Fullest statement is her later
confession in `events_Ch1_Global.po`:

> "Sudah begini sejak aku kecil." / "Dulu, aku mengira aku punya awan hitam yang terus
> mengikutiku ke mana-mana." / "Itu membuat orang lari dariku, membuat mereka membenciku." /
> "Rasanya seperti... berada di dekatku saja membuat orang tegang dan agresif." / "Untuk waktu
> yang sangat lama, aku mengira itu salahku." / "Aku mengira mungkin aku memang rusak, dan berbeda."

The café sequence (`events_Ch1_Global.po`) dramatises it before the ritual: "Seluruh auranya...
benar-benar meresahkan." / "Berada di dekatnya saja membuatku merinding." / "Aku bahkan nggak bisa
dapat yang sudah kubayar..." / "Aku tahu pergi keluar adalah ide buruk."

Her list (`ch1.po`): "Yang harus dilakukan" / "(sebelum aku mati)" / "- Keluar rumah" /
"- Makan masakan yang Ibu tinggalkan" / "- Mengisi tempat makan burung" / "- Memberi makan
Tamaghostku" / "- Berpamitan dengan Hiro". Narration (`events_Ch1_Global.po`): "Hal pertama di
Daftar Keinginan selalu yang paling sulit dicoret." / "Perubahan itu nggak nyaman." / "Sampai kamu
mencapai titik di mana nggak melakukan apa-apa lebih merusak daripada melakukan apa pun."

Interpretation: the list is framed by expected death/disappearance, not cheerful self-improvement.
Unavailable: the text does not state a concrete suicide plan; it states hopelessness, expectation
of death during the ritual, and willingness to disappear if that helps others. Do not overstate.

### 2. Home: Hiro the one attachment; parents distant

Confirmed (`events_Ch1_Global.po`): Hiro — "Aku percaya pada..." / "...Lacie!" / "Jangan ragu
bicara padaku kalau kamu mau." / "Kamu nggak pernah menggangguku, oke?"; Lacie internally:
"(Hiro... kamu terlalu gombal.)" / "(...tapi makasih.)". Hiro: "Seminggu lalu kamu bahkan nggak
membuka pintu depan!" / "Kamu sudah terkurung begitu lama!"; Lacie: "Nggak akan... kecuali aku
memperbaiki akar masalahnya." Hiro does not stop the ritual but asks care: "Selalu utamakan
keselamatanmu sebelum apa pun."

Parents (`events_Ch1_Home_1F_Livingroom.po`): "Ibu dan Ayah sering bepergian..." / "Aku bahkan
tidak tahu mereka di mana sekarang." Mother's call (`events_Ch1_Global.po`): "Kami sangat sibuk.
Kamu butuh sesuatu?" / "Kalau begitu, Ibu akan meneleponmu lain kali." Later to Sai: "Bahkan orang
tuaku benci berada di dekatku." / "Mereka meninggalkan rumah berminggu-minggu, dan membuat alasan
kalau aku minta ikut." / "Kakakku satu-satunya yang selalu ada untukku." / "Dan aku tahu betapa
beratnya itu baginya." / "Tanpa dia, aku..."

Key early statement on the bus (`events_Ch1_Global.po`): "Putri mereka berada di bus yang langsung
menuju kematian yang pasti." / "...mereka akan lebih bahagia tanpaku." / "...Bahkan kalau aku mati
dalam perjalanan ini, hidup akan lebih baik bagi mereka... dan Hiro." / "Entah aku berhasil atau
gagal... entah Lacie yang dikenal semua orang menghilang atau Lacie yang berbeda pulang ke
rumah..." / "...semua orang menang." Interpretation: she frames even her disappearance/death as a
win for everyone else; the ending challenges exactly this belief. Her motive is double: relief for
herself and stopping being a burden.

### 3. The ritual decision: last hope, not curiosity

Confirmed: objectives (`objectives_ch1.po`): "Cari benda-benda ritual" → "Siapkan ritualnya" →
"Gambar simbolnya" → "Ikat tali di kabel telepon" → "Atur jam alarm" → "Telepon Busnya" → "Naik
Busnya". Lacie (`events_Ch1_Global.po`): "Ini bukan ritual pertamaku, tapi..." / "Ini pertama
kalinya aku sengaja dibawa pergi ke dunia lain." Preparation (`events_Ch1_Home_2F_Bedroom_A.po`):
"...rune untuk ritualnya..." / "...garam, untuk membela diri..." / "Kalau informasi yang kudapat
akurat, ini tiketku untuk pulang." / "(Kamu memasukkan surat dan Daftar Keinginan ke dalam buku
catatan.)" Fear/failed attempt branch: "Aku nggak bisa melakukannya." / "Naik bus asing yang
membawaku menuju kematian nggak semudah kelihatannya." Successful boarding: "(Begitu aku masuk...
nggak akan ada jalan kembali.)" Later to Sai: "Jadi ritual ini... yah... ini harapan terakhirku." /
"Kalau aku gagal menemukan jawaban, aku mungkin akan menyerah..." / "...pada segalanya." / "Aku
nggak sanggup hidup seperti ini lagi." / "Aku nggak akan datang ke sini kalau belum menghabiskan
semua kemungkinanku sebelumnya." Interpretation: despair-driven courage, not thrill-seeking.

### 4. Bus and forest arrival: still hiding, beginning to ask

Confirmed: on the bus (`events_Ch1_Bus_B.po`): "Permisi..." / "Aku butuh bantuan." / "Ya, aku juga
nggak akan bicara denganku." Objective (`objectives_ch1.po`): "Jelajahi Hutan" / "Aku tiba di
tujuanku. Bisakah aku menemukan seseorang yang bisa membantuku?" With Aoi
(`events_Ch1_FairyRing_B1F_Bus.po`) she conceals being human and minimises: "(Sebaiknya nggak
mengatakan apa-apa soal itu...)" / "Aku cuma mencari seseorang yang bisa membantuku mengatasi
masalah." / "Nggak, nggak ada yang serius, mungkin." Interpretation: gradual development, no
sudden personality change.

### 5. Aoi and the fairy ring: first reciprocal rescue, being thanked and liked

Confirmed (`events_Ch1_Forest_Center.po`): Aoi — "Lacie!! Makasih!" / "Berkat idemu, kita berhasil
keluar!!" / "Kamu baik." / "Heheh, aku senang bertemu denganmu, Lacie!" Lacie gives the scissors:
"Kamu boleh menyimpannya." / "Aku akan baik-baik saja." Aoi: "Ini hadiah terbaik yang pernah
diberikan siapa pun padaku!" Parting thoughts: "(Itu akan menyenangkan.)" (meeting again) /
"(Rasanya aku seharusnya mengatakan lebih banyak... Kenapa aku seburuk ini dalam berkata-kata?)" /
"(Huh... aku harus memastikan untuk mengatakannya lain kali kita bertemu.)" Why it matters: first
clear counterexample to "being near me only harms people"; she imagines a next time. Interpretation:
Aoi does not cure her; the shift is experiential.

### 6. Kozmo and Milion: recognising herself in another; the problem gets a name

Confirmed (`events_Ch1_Forest_Center.po`): Lacie is first blunt to anxious, stuttering Kozmo
("Kenapa kamu seburuk itu dalam bicara?"), then apologises: "Maaf kalau aku kasar." / "Aku juga
nggak terlalu pandai... berinteraksi dengan orang." / "Aku nggak banyak berlatih." / "Menurutku
nggak apa-apa kalau kamu gagap." / "Setidaknya kamu masih bisa menyampaikan perasaanmu." Kozmo:
"Makasih sudah menenangkanku!" Milion: "Apa kamu tahu di mana aku bisa menghilangkan kutukan?" /
"Kamu harus mencari Red." / "Red menyembuhkan segala macam penyakit... Dengan harga yang mahal."
Lacie: "(Aku baru sebentar di sini dan aku sudah dapat petunjuk.)" / "Akhirnya..." / "Kutukan, ya?"
/ "Dan siapa... atau apa, yang mengutukku?" / "Dan kenapa?" Interpretation: she can say for Kozmo
what she cannot yet believe for herself; naming it "kutukan" externalises the problem — possibly
something done to her, with a cause and remedy, not only "aku memang rusak".

### 7. Rune and Red's treehouse: curse hypothesis explicit, Red absent

Confirmed (`events_Ch1_Forest_Red.po`): Lacie — "Aku tahu... ada sesuatu yang salah denganku." /
"Aku melakukan ritual ini untuk mencari tahu apa itu... dan cara memperbaikinya." / "Sesaat aku
sempat mengira aku mungkin kerasukan, tapi..." Rune — "Omong kosong, kerasukan adalah konsep
kuno." / "Kutukan!" / "99 persen penyakit di sini adalah kutukan!" / "Kamu harus mencari Red! Red
menghilangkan kutukan!" But: "Kebetulan, ini rumah pohon Red." / "Memang, Red sudah lama tidak ada
di sana." Redirect: "Ada mercusuar di utara pohon besar. Red sering pergi ke sana!" / "Tapi...
satu-satunya cara pergi ke utara dari sini adalah melewati situs terkunci." Warning: "Kalau ada
yang tahu kamu manusia, mereka akan langsung membunuhmu." Interpretation: hope-and-delay; the
specialist is absent, so Chapter 1 cannot complete via Red.

### 8. Locked site, Artist/Kett, lake, moths: competence, moral discomfort

Confirmed objectives (`objectives_ch1.po`): "Masuk ke Situs Terkunci", "Cari Sumber Cahaya",
"Cari 3 Kunci", "Cari Mercusuarnya", "Cari Dayung", "Singkirkan Monsternya", "Naik Perahunya",
"Singkirkan Ulatnya", "Para ngengat akan memberiku gagang pintu kalau aku menyingkirkannya..."
With Kett (`events_Ch1_Artist_1F.po`) she accidentally gives her name: "Namaku Lacie." / "(Tunggu...
Aku nggak seharusnya menyebutkan namaku begitu saja ke iblis!)" Moth bargain
(`events_Ch1_Global.po`): "Maukah kau berbaik hati membunuhnya untuk kami?" / "Kalau kami membunuh
sesama kami, kutukan akan menimpa kami." / "Tolong bunuh dia untuk kami. Kami bersedia memberimu
gagang pintu ini sebagai hadiah." / "(Haruskah aku membunuh ulatnya?)" Unavailable: .po alone does
not prove one canonical choice. Interpretation: growth is not clean heroism; survival depends on
bargains, concealment, morally grey tasks.

### 9. Facility: lighthouse missed, Sai met, choosing not to remain alone

Confirmed (`events_Ch1_Facility_Main_Hall.po`): "Jadi... aku pergi ke utara, tapi entah bagaimana
aku nggak menemukan mercusuarnya." / "Oh, aku nggak bisa melihat banyak karena kabut, jadi aku cuma
berusaha mendayung ke arah yang sama." Rune: "Mercusuarnya tidak ada di sini! kamu pasti salah
belok di suatu tempat." / "Dan tidak ada jalan untuk kembali keluar dari sini." / "Satu-satunya
jalan ke depan adalah turun lebih dalam." / "Tapi, aku dengar ada pintu terkutuk di bawah sana, di
suatu tempat." Lacie: "(Kalau ada pintu terkutuk, mungkin ada jalan keluar dari sini.)" / "(Atau
setidaknya, aku masih bisa pulang kalau terjebak.)" Meeting Sai (`events_Ch1_Global.po`): "Kamu
baru saja melempar garam ke wajahku?" / "Kukira kamu iblis." / "Aku Sai." Withholding
(`events_Ch1_Facility_Main_Hall.po`): "Aku nggak memberi namaku ke sembarang orang, Rune." / "Kamu
masih mencurigakan." / "Aku cuma lebih nyaman sendirian." Objectives shift to cooperation:
"Turunkan permukaan air", "Perbaiki liftnya", "Cari pintu terkutuk" (`objectives_ch1.po`).
Interpretation: original plan fails; arc shifts from "find the expert who will fix me" to "survive
with someone and decide whether to trust them".

### 10. Miss Knives' house: cage, lost items, rescuing Sai

Confirmed objectives: "Cari jalan keluar", "Cari benda-bendamu", "Bantu Sai kabur", "Cari dan
Lepaskan Segel 5 Benda Spesial" (`objectives_ch1.po`). Reluctance first
(`events_Ch1_MK_B2F_Cages.po`): "Dengar, kamu sebaiknya tidak tinggal di sini." / "Yah, sampai
jumpa." / "Kamu serius? Keluarkan aku dari sini!" / "Ah, tentu saja." / "Tentu, akan kucoba.";
thought: "(Sayang sekali buatmu... aku tidak mencari teman.)" Then: "Kuncinya cocok!" / "Makasih!"
/ "(Sai bergabung dengan kelompokmu.)" Name finally given: "Tunggu, setidaknya beritahu namamu,
dan aku akan membiarkanmu tenang!" / "...Huft." / "Lacie." Spider explains
(`events_Ch1_MK_Wisteria.po`): "Nggak ada yang kamu lihat ini nyata." / "Dia menciptakan tempat ini
dari keinginannya sendiri." / "Tapi rumahnya sebenarnya nggak ada." / "Untuk kabur..." / "Kamu harus
menghancurkan ilusinya." / "Ingatkan dia siapa dirinya." / "Atau lebih tepatnya... siapa dia bukan."
Interpretation: reluctance followed by chosen care, consistently, not instant heroism.

### 11. Five objects and Miss Knives/Lilith's memories: a mirror, not Lacie's past

Confirmed objects (`events_Ch1_MK_Livingroom.po`): "Pisaunya", "Kakinya", "Buku sketsanya",
"Cerminnya", "Kompres dinginnya"; "Bakar 5 Benda Spesial" in correct order (`objectives_ch1.po`).
Memories are Miss Knives/Lilith's (`events_Ch1_MK_Wisteria.po`): "Aku buta sejak bayi, jadi orang
tuaku berpikir untuk membuangku." / "Berkah pertama mengubah jalan hidupku." / "Aku bangun suatu
pagi dan aku bisa melihat." / "Orang-orang di desa menatapku, dan berbisik di belakangku." /
"Keesokan harinya, ibuku dibakar di tiang pancang." / "Dia bukan putriku." / "Tolong ambil pisau
ini..." / "Kamu memintaku bunuh diri..?" Continuation (`events_Ch1_Global.po`): "Aku hanya pion
pengorbanan dalam cerita yang lebih besar ini." / "Enam berkah membentuk kutukan." / "Apa aku
dikutuk?" / "Aku berharap mereka semua mati." Distinction: do not attribute the six blessings to
Lacie; text does not state same origin/mechanism. Interpretation (labelled): thematic mirror —
both feared for difference, both pushed toward disappearance/death; Lacie meets people who do not
only react with fear, Lilith's community moved to persecution/execution.

### 12. Confession to Sai: telling the whole story, not rejected

Confirmed (`events_Ch1_Global.po`): Sai — "Jadi, apa yang membuatmu melakukan ritual mematikan?" /
"Yah, biasanya orang yang datang ke sini entah sudah nggak punya apa-apa lagi untuk hilang dalam
hidupnya..." / "..atau mereka cuma bodoh dan nekat." / "Kamu yang mana?" Lacie: "Bodoh, mungkin." /
"Kurasa aku bisa cerita.... tapi ini akan panjang." / "...Ada sesuatu yang sangat salah denganku."
/ "Tidak... aku pasti entah kerasukan atau terkutuk." / "Itu mengisolasiku dari semua orang." /
"Jadi ritual ini... yah... ini harapan terakhirku." Warning: "Kamu sudah berada di dekatku, kamu
nggak merasakannya?" Sai: "Iya, kamu benar. Kamu punya aura aneh yang mengancam. Rasanya
berbahaya." / "Nggak menggangguku." / "Nggak. Kurasa aku pernah merasakan yang lebih buruk." Lacie:
"Itu nggak masuk akal. Pasti ada yang salah denganmu." Why it matters: she voluntarily tells what
she expects will cause rejection; Sai perceives the aura honestly and stays. Interpretation:
emotional centre of Chapter 1; curse not removed, its social meaning changes.

### 13. Illusion collapse, Sai's injury, choosing to return

Confirmed (`events_Ch1_MK_Livingroom.po`): "Ilusi ini seharusnya hancur sekarang, kan?" / "Kamu
lihat itu? Lukisannya membuka mata!" / "Oh sial, pintunya hilang!" Sai injured: "(Kakiku...
sakit...!)" / "Kalau kamu masih bisa bergerak, jalanlah duluan." / "Kamu uh.... Kamu akan kembali,
kan?" / "Ya." / "Makasih." Later reproach (`events_Ch1_Global.po`): "Tapi lain kali jangan tinggalkan
aku terkunci di sangkar." / "Aku bisa saja mati, tahu!?" / "Salahku." Lacie's disappointment: "Aku
hanya... belum menyelesaikan apa pun." / "Aku nggak menemukan Red, aku bahkan nggak menemukan
mercusuarnya." Sai: "Kamu masih punya waktu." / "Kamu belum mati." / "Itu pasti berarti sesuatu,
kan?" Interpretation: by her original criteria she failed; Sai reframes survival as meaningful.

### 14. Garden exit ritual and farewell: "before I die" → "after you recover"

Confirmed objective: "Lakukan ritual Paper Lily" / "Agar pintunya terbuka, suratnya harus dilipat
menjadi lili kertas dan ditaruh di toples." / "Pintunya terbuka. Aku bisa pulang."
(`objectives_ch1.po`). Ritual (`events_Ch1_Garden_ExitRitual.po`): "Pertama, ambil lili aslinya
dari vas..." / "Sekarang... buat lili kertas dari suratku..." / "Dan terakhir, letakkan di tempat
lili itu tadi." / "Pintunya terbuka. Cahaya putih masuk dari sana." Sai on the list
(`events_Ch1_Global.po`): "Daftar Keinginan sebelum kamu... mati?" / "Kamu belum menyelesaikannya."
/ "Kenapa kamu nggak membuat daftar baru?" / "Alih-alih daftar hal yang dilakukan sebelum kamu
mati..." / "Kenapa nggak membuat daftar hal yang dilakukan setelah kamu sembuh?" / "Mulai dengan
mentraktirku flan kesukaanmu itu." / "Dengan begitu kamu punya sesuatu untuk dinantikan." / "Aku
cuma merasa sayang kalau kamu menyerah." / "Hari ini menyenangkan." / "Kita hampir mati..." /
"Iya, tapi kita berhasil, kan?" / "Kurasa itu benar." Farewell: "Yah... ini dia." / "Jadi, uh...
sampai jumpa di sisi lain?" / "Sampai jumpa." Label (`ch1.po`): "Akhir Sejati 1-1 - Melawan Segala
Rintangan" / "Sampai jumpa di Bab 2!"

Interpretation: ending does not show her cured; it shows changed temporal orientation. Growth is
narrow and credible: evidence she can be helped, thanked, trusted, accompanied; she saved others;
she leaves alive, quest unfinished, future newly imaginable.

### Q1 confirmed vs interpretation vs unavailable

Confirmed: childhood-onset fear/hatred/aggression and self-blame; Hiro main support, parents
absent/distant in evidenced scenes; ritual as last hope; curse named, Red removes curses per
Rune/Milion, Red absent, lighthouse never reached in Ch1; help given/received with Aoi, Kozmo,
Rune, Sai; name given to Sai, confession made, not rejected; MK house is illusion/memory space,
five objects burned to break it; true end 1-1 and Chapter 2 continuation; dead ends 1-2..1-13 exist.

Interpretations: arc is self-erasure → future-orientation (bookends "(sebelum aku mati)" vs
"setelah kamu sembuh"); acceptance matters more in Ch1 than missing cure; Lilith as thematic
mirror; more agentic yet still awkward/fearful.

Unavailable: exact speaker per line; canonical order of optional scenes; canonical choices
(moth/caterpillar etc.); curse origin/who/when/why; Red's identity/price/ability; lighthouse
person; whether cured by ending (no line says aura gone; "setelah kamu sembuh" assumes future
recovery); post-door homecoming/Hiro/parents reaction; any Lacie role in Prologue; Chapter 2.

Summary: not "cursed girl finds cure" but isolated self-blaming girl expecting disappearance to
benefit others → last-hope ritual → fails to reach promised cure → helps others, is thanked, tells
truth, is accepted despite aura, survives MK illusion with Sai → leaves alive, quest unfinished,
future imaginable.

---

## Q2. Lacie and Rune, in chronological order

Scope note: Rune the person appears principally in `events_Ch1_Forest_Red.po` and
`events_Ch1_Facility_Main_Hall.po`, with references in
`events_Ch1_Forest_Lakeside_Tent_Interior.po`, `events_Ch1_Global.po`,
`events_Ch1_Facility_B1F_Hallway.po`, `events_Ch1_Facility_B2F_Bathroom.po`, `objectives_ch1.po`,
`items_ch1.po`, `characters.po`. Many other "rune" hits are rune stones (Prologue ritual object,
collectibles in `items_ch1.po`); no staged file states a connection between character Rune and the
Prologue protective rune beyond the shared word — unavailable/not confirmed. .po order is not
guaranteed play order; optional branches/repeatable topics are flagged.

### 1. Before they meet: no prior relationship shown

Confirmed: Rune first appears in Chapter 1 at Red's forest house; no Prologue meeting, no
childhood/family link. `characters.po` lists only "Rune". First encounter is strangers surprising
each other (`events_Ch1_Forest_Red.po`): "Kamu berhasil!" / "Kamu pasti sangat pandai menghindari
duri." / "Terima kasih." / "(Dia sepertinya ramah...)" / "Aku terkejut kamu bicara padaku...
sebanyak ini." / "Bicara adalah sarana komunikasi yang penting, bukan?" Bridge approach: "Ooh!
Karakter menarik muncul!" / "(Ada seseorang di sana?)" / "Sudah lama tidak ada yang datang!" / "Aku
harap kamu bisa sampai ke sini!" / "Hati-hati jangan sampai mati." Optional callback: "Mengabaikanku
seperti itu, padahal aku sudah menyemangatimu sampai ke sini dan segalanya!" / "(Padahal kamu tidak
benar-benar membantu...)" Interpretation: Rune begins as amused spectator/cheerleader, not rescuer.
Unavailable: whether thorn/trap/bridge lines are one approach or alternates; exact order.

### 2. First meeting: identification and the rune-for-trinkets bargain

Confirmed (`events_Ch1_Forest_Red.po`): "Tapi kamu... Sebenarnya kamu ini apa?" / "Namaku Rune dan
aku suka rune!" / "Apa kamu punya rune?" Branches: "Ya, aku punya." / "Luar biasa! Tolong berikan
padaku!" — or "T-tidak... aku tidak punya rune." / "Menarik." / "Manusia memang cukup aneh."
Standing arrangement: "Nanti, kalau kamu punya rune, tolong bawakan padaku!" / "Aku akan memberimu
pernak-pernik sebagai gantinya!" / "Oke." Identity exchange: "Jadi... apa kamu semacam roh?" /
"Tidak persis!" / "Kami sudah dikenal dengan banyak nama di masa lalu." / "Tapi manusia sering
menyebut kami \"iblis\"." / "Siapa namamu?" / "Lacie." / "Nona Lacie!" / "Jarang melihat manusia di
sekitar sini! Seru sekali!" / "Kamu MEMANG manusia, kan?" / "Ya. Kamu bisa tahu?" / "Sedikit."
Confirmed points: Rune's kind are called "iblis" by humans, by Rune's own statement; Rune addresses
her "Nona Lacie" thereafter in both main scenes; Lacie gives her real name readily (important later
with Sai); relationship begins transactional. Interpretation: warmth and self-interest presented
together; neither cancels the other. Unavailable: which branch a given player took; Rune's gender,
age, precise species (Sai later says "goblin ini", `events_Ch1_Facility_Main_Hall.po` — Sai's
annoyed word, not taxonomy).

### 3. Diagnostic turning point: Rune reframes her problem, gives a goal

Confirmed (`events_Ch1_Forest_Red.po`): Rune notices abnormality first: "Sebagian dari kami mungkin
berpenampilan seperti manusia, tapi mudah membedakannya dari manusia sungguhan!" / "Tapi kamu..." /
"...Ada apa denganku?" / "Meskipun kamu manusia, baumu agak seperti..." / "Aku tidak boleh
membicarakannya, tapi... itu seseorang yang sangaaat jahat." / "Siapa dia?" / "Membicarakannya akan
membawa 1000 tahun kesialan." Lacie confides: "Tolong, aku benar-benar butuh bantuan." / "Aku tahu...
ada sesuatu yang salah denganku." / "Aku melakukan ritual ini untuk mencari tahu apa itu... dan cara
memperbaikinya." / "Sesaat aku sempat mengira aku mungkin kerasukan, tapi..." Rune: "Omong kosong,
kerasukan adalah konsep kuno." / "Kutukan!" / "99 persen penyakit di sini adalah kutukan!" / "Apa 1
persen sisanya?" / "Pertanyaan konyol, tidak ada 1 persen itu!" / "Kamu harus mencari Red! Red
menghilangkan kutukan!" Confirmed: Rune detects by smell, refuses to name the evil someone, rejects
possession for curse, redirects quest to Red. Interpretation: Rune is her first interpreter of her
condition in this world; she internalises the framing — later to Sai (`events_Ch1_Global.po`):
"Hah! Kata gadis yang kerasukan!" / "Rune bilang kerasukan itu nggak ada, jadi mungkin ini
kutukan." Unavailable: who the evil someone is; whether diagnosis is correct; why name withheld
(taboo/fear/teasing).

### 4. Guidance with limits: helps only as far as asked

Confirmed (`events_Ch1_Forest_Red.po`): "Kebetulan, ini rumah pohon Red." / "Ini? Tapi tidak ada
siapa-siapa di dalam." / "Memang, Red sudah lama tidak ada di sana." / "Terima kasih, Rune." /
"Sama-sama, Nona Lacie!" / "Semoga beruntung, Nona Lacie!" Return friction: "Halo lagi, Nona
Lacie!" / "Red tidak ada di sana." / "Kenapa kamu tidak memberitahuku?" / "Kamu tidak bertanya." /
"Benar juga, kurasa." / "Apa kamu tahu cara lain untuk menemukan Red?" / "Aku tahu." / "...?" /
"Maukah kamu memberitahukannya padaku?" / "Tentu!" / "Ada mercusuar di utara pohon besar. Red sering
pergi ke sana!" Route/dangers: "Tapi... satu-satunya cara pergi ke utara dari sini adalah melewati
situs terkunci." / "Di dekat pohon besar ada gerbang terkunci. Kalau kamu melewatinya, kamu akan
sampai di danau dalam waktu singkat." / "Tapi di dalam sana cukup berbahaya." / "Dan kamu akan
membutuhkan cahaya. Karena di sana juga sangat gelap." Optional: "Terutama hutan dan... seekor
monster." / "Tidak apa-apa, dia tidak akan membunuhmu kecuali dia melihat atau mendengarmu!" /
"Itu satu-satunya jalan yang kuketahui." Fallback: "Pemilik mercusuar adalah teman Red, dia akan
tahu cara membimbingmu!" / "Dia tidak akan memakanmu, jangan khawatir!" Interpretation: guide who
answers what is asked, volunteers little, does not accompany; cordial and useful, not protective.

### 5. Friendliness question: why Rune doesn't harm her

Confirmed (`events_Ch1_Forest_Red.po`): "Kukira... \"iblis\" sepertimu akan lebih bermusuhan." /
"Itu dugaan yang wajar!" / "Dugaan yang sebaiknya kamu pertahankan." / "Kalau ada yang tahu kamu
manusia, mereka akan langsung membunuhmu." / "Hati-hati!" Optional: "Kenapa kamu tidak bermusuhan
seperti iblis lain?" / "Aku hanya sudah kenyang." Interpretation: darkest/most ambiguous beat —
literal (might otherwise eat/harm humans, merely satiated) or joke teasing her fear; text does not
disambiguate, Lacie does not pursue. Either way relationship does not read as safe; friendliness
explicitly not the norm, may not be principled. Unavailable: Rune's diet, literalness, future harm.
Optional personal topics: "Soal rune, kenapa kamu mengumpulkannya?" / "Aku suka rune!" / "Apa yang
kamu lakukan dengan rune-rune itu?" / "Menyukainya." / "Apa itu sebabnya namamu Rune?" / "Aku mungkin
pernah punya nama lain, tapi aku tidak ingat." / "Apa kamu tinggal di sini?" / "Tidak!" / "Aku sering
berpindah-pindah." / "Kenapa kamu datang ke rumah pohon Red ini?" / "Aku sedang mencari rune lagi!"
/ "Rune sedang menyenandungkan sebuah lagu." / "Kedengarannya sangat sumbang." Confirmed: itinerant,
came hunting runes, may have forgotten former name, collects purely from liking; narration shows
Lacie's casual familiarity.

### 6. Trade in practice, small familiarity

Confirmed item descriptions (`items_ch1.po`): "Jaring serangga pemberian Rune. Aku nggak tahu mau
kupakai buat apa." / "Pemotong baut pemberian Rune. Kelihatannya kuat." Exchange
(`events_Ch1_Forest_Red.po`): "Wow! Terima kasih! Kamu boleh mengambil sesuatu sebagai gantinya!" /
"Apa yang harus kulakukan dengan ini?" / "Tidak tahu! Mungkin nanti berguna." Optional item-on-Rune:
Alba overcharging — "Dia juga kadang memberiku rune, sebagai ganti koin." / "Biasanya sekitar 40
koin." / "Rune, kurasa dia mungkin menipumu." / "Tidak mungkin! Aku sangat suka rune!"; scissors —
"Nona Lacie, itu benda berbahaya!"; snack — "Aku tidak menyangka kamu akan mencoba meracuniku
secepat ini." / "Maaf." / "Tidak, terima kasih, aku tidak perlu tidur!" Interpretation: Lacie looks
out for Rune in a small way; poisoning joke works because demon/human danger is real; closest to
affection, still via trade/banter. Later reference (`events_Ch1_Forest_Lakeside_Tent_Interior.po`):
"Untuk diberikan ke Rune..?" / "Siapa sih Rune itu?" Confirmed: Rune known to Lacie, stranger to
moths; rune stones are things destined for Rune. Interpretation: Rune is a fixed point in her mental
map. Unavailable: which trinkets/order in a given playthrough.

### 7. Facility reunion: trust differential made visible (Sai scene)

Confirmed (`events_Ch1_Facility_Main_Hall.po`, `event_rune_facility`): "Ooh!" / "Nona L-" / "Sst!" /
"...?" / "Aku nggak memberi namaku ke sembarang orang, Rune." / "Sangat bijaksana!" / "Apa?!" /
"Kamu memberi tahu goblin ini namamu, tapi nggak memberi tahuku?" / "Kamu masih mencurigakan." /
"Memangnya aku bisa apa dengan namamu? Ini konyol." / "Aku pernah membaca kutukan yang bisa
membunuh seseorang hanya dengan menulis namanya di buku catatan." Confirmed: Lacie silences Rune to
keep name from Sai; Rune instantly approves; Sai offended; Lacie's reason: Sai suspicious, names
usable in curses. Interpretation: clearest relative-trust measure — Rune inside the name circle,
travelling companion Sai outside; staged as hierarchy, Sai reads it so. Prior Rune–Sai acquaintance:
"Halo, Tuan Sai!" / "Yo." / "Rune, kamu mengenalnya?" / "Ya! Meskipun pertemuan aku dengan Tuan Sai
sering singkat, karena dia tidak memberi aku rune." / "Beri aku kelonggaran, kawan, benda-benda itu
nggak tergeletak begitu saja di mana-mana." / "(Sebenarnya benda-benda itu memang tergeletak begitu
saja, sih...)" Confirmed: brief prior encounters; Rune measures relationships partly by rune-giving.

### 8. Facility oracle: no way back, only deeper

Confirmed (`events_Ch1_Facility_Main_Hall.po`): "Bagaimana kamu sampai di sini?" / "Aku berjalan." /
"Sayangnya, aku masih mencari mercusuarnya." / "Mercusuarnya tidak ada di sini! kamu pasti salah
belok di suatu tempat." / "Dan tidak ada jalan untuk kembali keluar dari sini." / "Apa?" / "Kita
terjebak di sini?" / "Mungkin. Beberapa gagang pintu hanya satu arah." / "Satu-satunya jalan ke depan
adalah turun lebih dalam." / "Tangganya tepat di sana!" / "Itu kelihatan seperti jalan buntu." /
"Ya, kematian sangat mungkin terjadi setiap saat!" / "Tapi, aku dengar ada pintu terkutuk di bawah
sana, di suatu tempat." / "Kalau kamu beruntung, pintu itu mungkin membawa kamu ke suatu tempat!" /
"Atau kalau kamu tidak beruntung, mungkin tidak!" Lacie converts hearsay to plan: "(Pintu terkutuk
lagi, ya...)" / "(Kalau ada pintu terkutuk, mungkin ada jalan keluar dari sini.)" Objectives codify
source (`objectives_ch1.po`): "Satu-satunya jalan keluar dari fasilitas adalah turun lebih dalam,
kata Rune." / "Rune bilang seharusnya ada pintu terkutuk yang menuju ke luar, di suatu tempat jauh
di dalam fasilitas ini." Later navigation by Rune's word: "Kita harus mengikuti kata Rune dan pergi
lebih dalam ke bawah." (`events_Ch1_Facility_B1F_Hallway.po`); "(...dan Rune bilang nggak ada jalan
keluar.)" (`events_Ch1_Facility_B2F_Bathroom.po`, during Hiro call while telling Hiro all is fine);
"(Itu mustahil... apa Rune mengharapkan kita berenang?)" (`events_Ch1_Facility_Main_Hall.po`).
Confirmed: information is hearsay ("aku dengar"), probabilistic, cheerfully fatalistic; Lacie builds
objectives on it, cites it under stress, hides worst implication from Hiro. Interpretation: function
repeats with higher stakes — destination in forest, only direction (down) in Facility; Rune orients
and stays behind, does not join/escort/share risk.

Staying behind explicit (no-Sai variant): "Kalau tempat ini jalan buntu, bagaimana rencanamu untuk
pergi?" / "Aku akan tinggal di sini sebentar lagi!" / "Tapi setelah itu?" / "Setelah itu apa?" /
"Bagaimana rencanamu keluar?" / "Aku tidak berencana keluar untuk saat ini! Aku akan tinggal
sebentar lagi!" / "Nona Lacie, aku akan tinggal di sini sebentar lagi!" / "Aku mengerti..."
Unavailable: why (can leave/trapped/hunting runes/other). Lacie uses Rune as informant on Sai:
"Apa kamu menghilangkan Tuan Sai?" / "Kurang lebih begitu." / "Aku cuma lebih nyaman sendirian." /
"Ooh! Aku juga begitu!" / "Apa kamu tahu hal lain soal Sai? Orang seperti apa dia?" / "Dia tidak
pernah membicarakan dirinya sendiri." / "Dan dia tidak pernah memberi aku rune." / "Apa dia iblis?"
/ "Dia bukan!" / "Meskipun ada sesuatu yang berbeda darinya." / "Sama seperti kamu, Nona Lacie, aku
tidak langsung bisa tahu kalau dia manusia." / "Biasanya aku bisa menciumnya dari cukup jauh!"
Confirmed: Sai not demon, but like Lacie not immediately readable as human. Interpretation: Rune
only character explicitly linking Lacie and Sai as same kind of anomaly, deepening first-meeting
smell reaction. Other topics: primals ("Mereka disebut primal." / "Sebaiknya jangan mendekati
mereka."), rituals ("Banyak ritual?" / "Dan... kamu selamat?" / "Rune memantul naik turun."), map
trade: "Ooh!" / "Aku punya benda yang tepat untuk kamu!" / "Ini peta!" / "Nah, ini untukmu!" / "Aku
suka rune!" / "Hore! Hari ini hari beruntungku!" Ambiguous line: "Oh, kamu boleh menyimpannya!" /
"Rune tidak membutuhkannya kembali." Unavailable: referent, mandatory/optional status of map trade.

### 9. After Facility: cited authority, not present companion

Confirmed: no later in-person Rune appearance in later-named location files in staged set; Rune
persists as citation. Callback (`events_Ch1_Global.po`, after MK sequence): "Jadi, ini jalan buntu?"
/ "Iya." / "Begitu." / "Seperti kata Rune..." / "Kamu terdengar kecewa." / "Aku hanya... belum
menyelesaikan apa pun." / "Aku nggak menemukan Red, aku bahkan nggak menemukan mercusuarnya."
Interpretation: measuring failure against Rune's original directions. Unavailable: which statement
recalled; exact chronological placement vs every Facility event; Rune's fate, later reunion, Chapter
2, whether guidance ultimately correct.

### Q2 summary

Confirmed: strangers → trading partners → trusted informant; Rune orients twice (curse/Red/
lighthouse; no-way-back/down/cursed-door hearsay), cited in objectives/thoughts both phases; help
real but bounded (answers, warnings, useful items — net, bolt cutters, map — cheerleading; withholds
unasked info, refuses evil name, stays behind by stated choice); warmth with edge ("Nona Lacie",
bouncing, teasing vs "langsung membunuhmu", "Aku hanya sudah kenyang", unresolved joke/fact); Rune
first reader of Lacie, parallels her with Sai.

Interpretations: friendly-demon counterpoint insisting hostility is safe assumption; register fond/
grateful/bantering, not intimate — no confidences beyond curse explanation, no shared travel/rescue/
stated friendship label; "trusted trading partner and guide" is what evidence supports, "friends"
goes beyond; significance disproportionate to screen time because Lacie keeps citing Rune when absent.

Unavailable: exact order/optionality of approach lines, optional topics, item jokes, map trade;
branches taken; gender/age/species/diet/former name/reason for staying; evil someone's identity;
truth of diagnosis/hearsay; person-Rune vs Prologue runes; fate/post-Facility appearances.

---

## Q3. Recurring symbols and concepts

Method: searched Indonesian msgstr including items, objectives, dialogue, signs, choices,
`${item:...}` placeholders. False positives excluded: lilin (candle) ≠ lili; Lilith ≠ lily; generic
situs (website), generic gerbang, gagang katup (valve handle) not counted as named concepts.
Counts are PO entries including repeats, not unique objects/scenes. Only text-supported
interpretations included.

### 1. Lily — bunga lili / lili / Paper Lily

Inventory: 24 word-boundary lili/Lily occurrences + teratai air (water lilies). Title/meta (6):
`ch1.po` "Selamat sudah sejauh ini di cerita Paper Lily!"; `core.po` "Paper Lily Logo", "Paper Lily
OST"; `prologue.po` "Yang baru kamu mainkan adalah prolog Paper Lily…"; `save.po` "Paper Lily: Bab
1", "Paper Lily: Bab 2". Items/objectives: `items_prologue.po` "Bunga putih yang kutemukan di
rumput. Kelihatannya bunga lili... kurasa." / "Bunga putih yang kuambil dari vas. Mungkin bunga
lili."; `items_ch1.po` "Gagang pintu. Bentuknya seperti lili putih." / "Cara Melipat Lili Kertas" /
"Petunjuk melipat selembar kertas agar terlihat seperti bunga lili." / "Bunga Lili" / "Bunga lili.
Aku harus membawanya pulang."; `objectives_ch1.po` "Lakukan ritual Paper Lily" / "Agar pintunya
terbuka, suratnya harus dilipat menjadi lili kertas dan ditaruh di toples." Events:
`events_Ch1_Facility_B1F_PrivateRoom_A.po` "Hamparan kecil bunga lili putih.";
`events_Ch1_Facility_Main_Hall.po` "(Instruksinya melibatkan melipat surat ritualku menjadi lili
origami, dan meletakkannya di semacam vas.)"; `events_Ch1_Forest_Lakeside_2.po` "Teratai air merah
muda terlihat di sana."; `events_Ch1_Global.po` "Aku cuma perlu membuat bunga lili dan menaruhnya di
vas, kan?" / "(Petunjuk cara membuat bunga lili kertas.)"; `events_Ch1_Garden_ExitRitual.po`
"Pertama, ambil lili aslinya dari vas..." / "Sekarang... buat lili kertas dari suratku..." / "Dan
terakhir, letakkan di tempat lili itu tadi." / "Lili kertasnya sudah di tempatnya."

Literal function confirmed: (1) real flower replaced by folded letter; objective result "Agar
pintunya terbuka…". (2) Paper lily is ritual mechanism linked to return doorknob/instructions
("Hampir seperti ritual"). (3) Real lily is carry-home item; reason/consequence unstated there.
(4) Prologue flowers only tentatively lilies ("kurasa", "Mungkin"); item names stay "Bunga Putih",
"Bunga Putih Basah". (5) Lily form recurs on white doorknob — confirmed design link. (6) Field/water
lilies environmental, no ritual function assigned.

Supported interpretation: substitution/exchange grounded in procedure (personal letter takes real
lily's place so door opens); title materially enacted (literally makes paper lily from letter);
return/home connection supported but unexplained (paper lily opens exit; real lily must be brought
home; not stated same flower or causal).

Not confirmed/unavailable: no line assigns purity/death/rebirth/innocence/mourning/resurrection —
unsupported from this source; purpose of bringing real lily home; whether prologue flowers, garden
lily, carry-home Bunga Lili, white-lily doorknob are same kind beyond appearance; container word
inconsistency vas (events) vs toples (objective) unresolved — intentional or translation issue.

### 2. Doorknob — gagang pintu

Inventory: 64 entries with gagang pintu or doorknob placeholder + "gagang itu"
(`events_Ch1_Facility_B2F_Lab.po`: "Lumayan seru melihat ke mana gagang itu membawamu.").
Items (`items_ch1.po`): "Gagang Pintu Pulang" — "Katanya ini tiketku pulang. Kubeli secara online.";
"Gagang Pintu Berbunga" — "Gagang pintu. Kutemukan tergeletak begitu saja."; "Pecahan Gagang Pintu"
— "Potongan-potongan gagang pintu. Aku nggak bisa menyatukannya sendiri." (library + lighthouse
fragment contexts); "Gagang Pintu Abu-Abu" — "Gagang pintu. Simbolnya sama seperti di suratku.";
"Gagang Pintu Putih" — "Gagang pintu. Bentuknya seperti lili putih."; "Gagang Pintu Bermata" —
"Gagang pintu dari para ngengat. Mungkin bisa dipakai di pintu yang ada slotnya itu."
Objectives: "Para ngengat akan memberiku gagang pintu kalau aku menyingkirkannya..." / "Gunakan
Gagang Pintunya" / "Aku dapat gagang pintu dari para ngengat. Kelihatannya ini satu-satunya jalan ke
depan." Events: moth offer "Tolong bunuh dia untuk kami. Kami bersedia memberimu gagang pintu ini
sebagai hadiah." / "Tanpa gagang pintu itu... aku nggak bisa pulang!" (`events_Ch1_Global.po`);
"Ambil saja gagang pintu bodoh itu dan pergi!" (`events_Ch1_Forest_Lakeside_Tent_Interior.po`); "Apa
kamu mengumpulkan gagang pintu, Nona Lacie?" (`events_Ch1_Forest_Red.po`); "Ini... gagang pintu
menuju mercusuar?" (`events_Ch1_Facility_B3F_East.po`); fragment pickups
`${item:ch1.doorknob_library_fragment}` (Lakeside_2, Secret_1, Red_Path),
`${item:ch1.doorknob_grave}` (Lakeside_3). Slot doors (`events_Ch1_Forest_Lakeside_North.po`):
"(Kamu tidak bisa memasang gagang pintu yang belum lengkap...)" / "Sebuah pintu dengan dua gagang
pintu." / "Pintu aneh dengan dua gagang pintu... dan slot kosong untuk memasang lebih banyak lagi."
/ "Luar biasa... ${item:ch1.doorknob_return} milikku pas sekali. Ternyata bukan penipuan..." / five
state lines "Aku sudah memasang gagang pintu pulangku. Aku sebaiknya tidak pergi ke mana-mana lagi."
/ "Pasang gagang pintu?" choices Abu-Abu/Bermata/Putih/Berbunga/Pulang / "Kamu yakin ingin memasang
gagang pintu ini?"; `events_Ch1_Facility_B3F_Exit.po` choices Abu-Abu/Putih/Pulang;
`events_Ch1_Facility_Main_Hall.po` "Mungkin. Beberapa gagang pintu hanya satu arah." Purchase/forum
(`events_Ch1_Global.po`): "ada gagang pintu dijual? habis ini apa? mesin cuci!?" / "aku senang punya
situs ini meskipun didanai Gagang Pintu Besar haha >_>" / "Di situlah aku memesan
${item:ch1.doorknob_return}-ku."; `events_Ch1_Home_Exterior_Back.po` "(...Dan gagang pintu ini bukan
cuma penipuan online...)" / "Katanya aku bisa memakai ini di pintu khusus dan itu akan membawaku
pulang." Mirror handle separate (`events_Ch1_Forest_Center.po`): "Tapi kamu menyadari ada gagang
pintu di cermin itu." — makes mirror door-like, interrupts breaking; not identified as portable slot
doorknob.

Literal function confirmed: portable destination keys inserted in slot/cursed doors, different
destinations (lighthouse; return = "tiketku pulang"); can be one-way/risky, linked to trapped;
installing return is commitment point (repeated warning, confirmation); incomplete cannot be used/
reassembled by Lacie alone; obtained via exchange/reward/discovery/online purchase; designs carry
marks (gray = letter symbol, white = lily, flower, eye).

Supported interpretation: route/destination choice (interface literally asks which + confirmation);
risk/irreversibility explicit; return links commerce and ritual (bought online, suspected scam, fits,
ritual instructions) — textual juxtaposition; collectibility acknowledged in-world, completeness
requirement/effect unstated.

Not confirmed: destinations of gray/white/flower/eye unnamed in descriptions; `${item:ch1.doorknob_grave}`
identity not expanded in msgstr, do not assume; manufacturer/seller, slot system mechanics, why
designs lead where; mirror handle removable/portable/same system; no line calls doorknobs symbols of
agency/freedom/trauma/escape — route choice + one-way risk supported, broader metaphors not.

### 3. Bucket list — Daftar Keinginan

Inventory: 7 exact-phrase entries + 2 defining descriptions. Item (`items_ch1.po`, normal+hidden):
"Daftar Keinginan" — "Daftar hal yang ingin kulakukan sebelum mati." Events:
`events_Ch1_Home_2F_Bedroom_A.po` "(Kamu memasukkan surat dan Daftar Keinginan ke dalam buku
catatan.)"; `events_Ch1_Forest_Center.po` "Aku bisa mencoret \"dicerna hidup-hidup\" dari Daftar
Keinginanku."; `events_Ch1_Global.po` "Daftar Keinginan sebelum kamu... mati?" / "Daftar
Keinginanmu? ...Sebelum kamu mati?" / "Hal pertama di Daftar Keinginan selalu yang paling sulit
dicoret." Surrounding: "Kamu belum menyelesaikannya." / "Maksudku, daftar itu terlihat cukup
menyedihkan." / "Kenapa kamu nggak membuat daftar baru?" / "Alih-alih daftar hal yang dilakukan
sebelum kamu mati..." / "Kenapa nggak membuat daftar hal yang dilakukan setelah kamu sembuh?" /
"Dengan begitu kamu punya sesuatu untuk dinantikan." / "Aku cuma merasa sayang kalau kamu
menyerah." First-item passage: "Kalau kita bisa menyelesaikan satu item saja, sisanya pasti akan
mengikuti. Kita cuma perlu mulai." / "Memilih mengerjakan PR itu sulit. Memilih membersihkan kamarmu
itu sulit. Memilih bangun dari tempat tidur itu sulit." / "Perubahan itu nggak nyaman. Selalu lebih
mudah membiarkan segalanya apa adanya. Membiarkan arus membawamu." Note: Q1 found list contents in
`ch1.po` (Keluar rumah etc.); Q3 search of exact phrase did not surface enumerated contents in those
entries — contents exist in ch1.po, see Q1.

Literal confirmed: explicitly before-death list despite name emphasising wishes; unfinished
("Kamu belum menyelesaikannya", undisputed); physical/carried document in notebook; rhetorically
crossed off ("dicerna hidup-hidup" sarcastic, not proven written item); object of interpersonal
concern, proposed replacement.

Supported interpretation: shift anticipated death → future after recovery explicitly proposed
("sebelum kamu mati" vs "setelah kamu sembuh", "sesuatu untuk dinantikan"); starting/change theme
explicit (first item, homework, cleaning, getting up, passive drift); associated with giving up in
speaker's view ("sayang kalau kamu menyerah") — speaker interpretation, not neutral narration.

Not confirmed: "dicerna hidup-hidup" genuine item; Lacie explicitly accepting after-recovery list in
immediate exchange; diagnosis/prognosis/medical possibility of "sembuh"; completing items as gameplay
objective (no objective names it).

### 4. Locked Site — Situs Terkunci

Inventory: 15 entries. Objectives: "Masuk ke Situs Terkunci" / "Kelihatannya satu-satunya jalan ke
utara mungkin lewat Situs Terkunci." / "Katanya, aku akan butuh cahaya untuk berjalan masuk ke Situs
Terkunci." Items: four "Catatan Pemburu Harta Karun 1–4" — "Catatan yang kutemukan. Isinya tentang
Situs Terkunci." Events: `events_Ch1_Forest_Center.po` "Untuk saat ini, aku harus melewati situs
terkunci itu." sign "Selatan: Stasiun Kereta.\nTimur: Situs Terkunci.";
`events_Ch1_Forest_Grave.po` "Aku hanya bisa terus memperingatkan semua orang, dan berharap situs
terkunci itu tidak memakan korban lagi."; `events_Ch1_Forest_Red.po` route questions;
`events_Ch1_Red_B1F.po` "Kamu bakal mati kalau melewati situs terkunci itu, tahu?" Unnamed context:
Entrance — "Gerbang yang terkunci dengan 3 gembok." / "\"DILARANG MASUK. RISIKO CEDERA SERIUS ATAU
KEMATIAN\"." / "\"Karena insiden primal baru-baru ini, kami meminta warga yang cukup bodoh untuk
masuk agar menutup gerbang di belakang kalian.\"" / "Jalan ini terlihat sangat gelap dan
berbahaya..." / "Aku mungkin tidak bisa kembali setelah melewati sini..."; LockedSite — "Ada cukup
banyak darah di tempat ini." / "Sisa-sisa seseorang. Kamu tidak bisa tahu apakah itu manusia atau
bukan." / "Jejak kelopak berakhir di sini." / "Mereka tidak sampai ke pintu keluar..."; Red —
monster/light/hide warnings (Q2); Global note — "Mereka menguncinya karena serangan primal, keadaan
mulai lepas kendali." / "Tolong hati-hati saat melewatinya!"; objectives "Cari 3 Kunci".

Literal confirmed: fenced padlocked forest area on route north (east per sign, toward lake/
lighthouse); dangerous darkness + monster/primal, needs light, hide, may die; history of victims
(grave hope, blood, remains, petal trail ends before exit); controlled by three padlocks/keys +
signage; documented by four treasure-hunter notes, contents not in descriptions.

Supported interpretation: forced dangerous shortcut/progression bottleneck (only known way north +
may kill); institutional containment (fence, padlocks, prohibition, close gate behind); prior failed
crossings (blood/remains/grave/petal trail), victim identities unestablished.

Not confirmed: original purpose before locking; whether "Situs" implies research/ritual/
archaeological/simply location; full note contents; exact monster/primal/remains relationship; no
explicit symbolism (forbidden knowledge/trauma/death) stated — danger/containment/forced passage are
supported functions.

### 5. Daytime/Daylight Gate — Gerbang Siang Hari

Inventory: 14 exact-name entries. Item/objectives: "Papan Biru" — "Tertulis \"Gerbang Siang Hari\"."
(`items_ch1.po`); "Kurasa aku bisa membuka jalan menuju Gerbang Siang Hari kalau memutar papan biru
ke arah yang benar." / "Buka Gerbang Siang Hari" / "Ada gerbang yang menghalangi jalanku. Aku harus
mencari cara membukanya." (`objectives_ch1.po`). Gate (`events_Ch1_Forest_Entrance.po`): "Gerbang
logam yang terlihat berat." / "Apa ini Gerbang Siang Hari?" / "Apa hubungannya dengan siang hari?" /
"Gerbang menghalangi jalanmu." plaque "\"Gerbang Siang Hari\"\n\"(Pada siang hari, gerbang terbuka
dan lampu-lampu mati.)\"" / "Siang...? Aku bahkan nggak tahu sekarang jam berapa..." / "Apa ada cara
aku bisa membuka ini tanpa menunggu?" Signs: Path_1 pointing ahead; Path_2 three rotatable + one
fixed "Papan ini bertuliskan \"Gerbang Siang Hari\". Putar?"; Station_Platform restored sign;
Station_Tracks_2 fallen sign.

Literal confirmed: heavy metal gate blocking progress, objective open it; stated rule time/light
(daytime opens, lamps off); Lacie doesn't know time, seeks workaround (lamps/cables/button context,
name entries alone don't fully explain solution); blue signs navigation/rotation puzzle toward it
(loose rotatable, fixed, fallen, restorable; objective rotating correctly opens path); name mostly
encountered via signage before gate.

Supported interpretation: progression gate controlled by environmental conditions (daytime/lamps,
sign orientation, route-finding); time uncertainty explicit, "daytime" unreliable/transparent
condition; wayfinding part of concept (destination located by orienting markers, not merely unlocked).

Not confirmed: opening cause (natural daylight/lamp state/sign orientation/electrical/combination)
not fully established by name entries; actual time/day-night cycle; builder/why daytime/why lamps
linked; no explicit dawn/hope/safety/exposure/rebirth symbolism — mechanical/navigational reading
supported.

### Cross-concept links confirmed

Lily↔doorknob (white shaped lily; return instructions fold letter); lily↔home/exit (paper opens
exit, real brought home); doorknob↔route choice + one-way risk; bucket list↔proposed future;
Locked Site↔forced route despite danger/darkness/padlocks/victims; Daylight Gate↔sign puzzle +
daytime/lamp rule. No broader unified symbolic system explicitly stated.

---

## Q4. Major revelations and earlier foreshadowing

Alternate/dead-end material identified, not proof of main timeline.

### 1. Rituals real, systematised, one-way traps; "protective" rules shorten survival

Revelation: `events_Prologue_Nightmare_3.po` — "Surat-surat emas yang tidak tersegel berserakan di
lantai." / "Kelihatannya itu ritual-ritual dengan berbagai judul." / "Semua ini datang dalam surat
emas... apa semuanya berhasil?" / "Sekarang setelah kamu bisa membuktikan ritual-ritual ini berhasil,
kamu tidak punya cara untuk kembali dan memberi tahu siapa pun." / "Pengetahuan itu akan mati
bersamamu." `events_Prologue_Nightmare_5.po` — "…tapi ritual-ritual ini tidak punya jalan kembali.
Ritual-ritual ini tidak pernah dirancang seperti itu." / "Kenapa kamu memberi mangsamu jalan keluar?"
`events_Ch1_Library_Doorknob.po` — "Setiap manusia yang masuk ______ melalui ritual dilacak dengan
cermat." / "Rata-rata waktu bertahan hidup manusia yang tercatat setelah mengikuti aturan ritual: 15
menit." / "Rata-rata waktu bertahan hidup ________ melanggar aturan ritual: 140 menit." / "Rata-rata
tingkat kepatuhan terhadap aturan ritual: 98,31%"

Foreshadowing: ritual letter rules as protection (`events_Prologue_Club_Occult.po`): "Kamu harus
selalu menutup pintu di belakangmu. Membiarkannya terbuka bisa menarik perhatian yang tidak
diinginkan." / "JANGAN biarkan rune lepas dari genggamanmu. Itu satu-satunya perlindunganmu." /
"JANGAN membawa senjata apa pun. Jika kamu mempersenjatai dirimu, mereka juga akan melakukannya." /
"Wajar jika kamu merasa tidak sendirian. Kamu memang tidak akan sendirian." Kat assumes opposite
(`events_Prologue_Global.po`): "Kalau seperti yang lain yang pernah kucoba, hasilnya nggak akan
terjadi apa-apa." / "Kita mungkin cuma bersih-bersih lalu pulang. Ritual-ritual ini penipuan, tahu?"
Forum warning before bus ritual (`events_Ch1_Global.po`): "Turunlah dari bus sebelum akhir rute, apa
pun yang terjadi." / "Kalau kamu cari ritual yang aman, kamu salah tempat." Lacie's letter repeats:
"JANGAN bawa senjata apa pun bersamamu."

Confirmed: multiple golden-letter rituals; some transport humans; nightmare voice calls entrants
prey, return never designed; record claims rule-followers survive far less than rule-breakers.
Interpretation: obedience itself assists receivers; exact mechanism/every rule harmful unstated.
Unavailable: letter authors/senders, recipient selection, trackers, redacted words, same destination/
purpose for all rituals.

### 2. Kat searching for someone; hooded figure knows Kat, father, danger

Revelation: Annie (`events_Prologue_Global.po`): "Kamu tidak akan menemukan dia dengan cara ini,
tahu?" Nightmare (`events_Prologue_Nightmare_4.po`): "Ibumu akan hancur saat tahu sekarang dia
benar-benar sendirian." / "Tidak ada suami, tidak ada anak perempuan. Semua orang meninggalkannya.
Kasihan sekali." (`..._Nightmare_5.po`): "Kamu tidak bisa mengucapkan selamat tinggal pada ayahmu
waktu itu, dan sekarang kamu juga tidak akan bisa mengucapkan selamat tinggal pada ibumu." /
"Bagaimana kalau kukatakan seseorang yang kamu kenal ada di sini bersamamu?" Alternate K7 hooded
figure (`events_Prologue_Ending_K7_3.po`): "Yah, ini bukan duniamu, tepatnya." / "Kalau kamu belum
sadar sampai sekarang, ritualnya berhasil." / "Ritual itu akan membawamu ke tempat yang darinya kamu
tidak akan pernah kembali." / "Cuma seseorang yang sudah melihat terlalu banyak manusia mati." If
blueprint given: "Kamu melakukan hal yang benar, Kat. Ayahmu akan senang."

Foreshadowing: compulsive attempts (`events_Prologue_Club_Occult.po`): "Sebenarnya, aku melakukan hal
yang sama seperti kalian... Tapi ini lebih seram daripada permainan kalian." / "Nanti kukabari hari
Senin bagaimana hasilnya." Annie: "Bagaimana kalau kamu malah memanggil hantu atau iblis dan membuat
jiwamu terkutuk selamanya di dunia bawah?" / "Kamu akan tetap melakukan apa pun yang kamu mau, apa
pun yang kukatakan, kan?" Impossible rooms K7_1/K7_2: "Tapi... kita bahkan belum menyelesaikan
ritualnya! Apa yang terjadi?" / "Artinya entah sekolah ini punya banyak ruangan yang kelihatan
terkutuk dan rahasia gelap, atau ini bukan sekolah lagi."

Confirmed: Kat seeks particular person; father absent/missed goodbye; hooded figure knows Kat,
claims father would approve stopping. Interpretation: may seek father/answers about him — plausible
juxtaposition, not explicitly identified. Unavailable: sought identity, Annie relationship, hooded
identity, father's fate, connection to Sai or Ch1 "Kat kecil" shop mention.

### 3. Council, guardians, stones, opposition to Lilith predate facility

Revelation: K7_2 — "CATATAN PERTEMUAN 176" / "…ketidaksepakatan soal pembagian...." / "…tugas kedua
para penjaga..." / "…pengumpulan batu dari setiap..." Facility council room
(`events_Ch1_Facility_B2F_CouncilRoom.po`): "CATATAN RAPAT 221" / "…para anggota semakin
gelisah...." / "…menyatakan ketidaksetujuan terhadap Lilith..." / "…mungkin berencana
menggulingkannya..." / "…bisa jadi buruk dengan sangat cepat..." Miss Knives (`events_Ch1_Global.po`):
"Api..." / "Lilith... lagi..." / "Bagaimana? Tapi bagaimana? Bagaimana?"
Foreshadowing: nightmare office (`events_Prologue_Nightmare_Office.po`): "Buku-buku tentang
pengalaman keluar dari tubuh." / "Tumpukan buku. Yang paling atas berjudul ‘Penggambaran trauma
psikologis pada pasien penelitian.’" / "Beberapa buku tentang perubahan fisiologis pada manusia di
lingkungan tertentu." Partly English redacted fragment "______val of souls from_____avel below
the_____ot follow instructions____velope______." — do not reconstruct.
Confirmed: numbered council meetings, guardian tasks, stone collection, opposition/possible overthrow
of Lilith. Interpretation: Lilith holds/held authority provoking organised opposition; ruler/opponent/
creator/prisoner/weapon unestablished. Unavailable: Lilith identity/status, council membership/
purpose, guardians, stones, division, Meeting 176 vs 221 same crisis.

### 4. Human souls regulated resource; facility imprisonment/testing/extraction

Revelation: `events_Ch1_Library_Doorknob.po` — "Iblis dapat mendeteksi jiwa manusia dari jarak
setidaknya lima meter." / "Iblis tidak akan ragu membunuh dan memakan ______" / "Peraturan _____ tidak
mengizinkan konsumsi jiwa secara bebas ________ harus dilaporkan." / "Setiap permintaan ________
melalui saluran yang sesuai." Lab (`events_Ch1_Facility_B2F_Lab.po`): "Jiwa tidak berada di lokasi
fisik tertentu." / "Seluruh torso harus dibedah agar ekstraksi berhasil." / "Meja operasi. Ada noda
darah samar." / "Kelihatannya tulang manusia." / "Kandang berisi tulang." Cells
(`events_Ch1_Facility_B2F_Dungeon_1.po`): "Subjek 66. Usia: 38. Jenis kelamin: Perempuan. Status:
Tidak berdaya. Ekstraksi dijadwalkan. Prioritas: Sedang." / "Subjek 37. Usia: 13. Jenis kelamin:
Laki-laki. Status: Tidak berdaya. Ekstraksi ditunda. Menunggu hasil lebih lanjut. Tes lanjutan
dijadwalkan. Prioritas: Tinggi." Dungeon_2: "Subjek D5. Usia: 100-150. Status: Dorman. Menunggu tes
lebih lanjut." / "Subjek D8. Usia: Tidak diketahui. Status: Sangat aktif. Menunggu tes lebih lanjut."
Alternate Ending 1-4 (`events_Ch1_Global.po`): "Kalau dia mati sebelum ekstraksi, bos akan marah pada
kita." / "Cukup. Dengan subjek yang sangat sedikit akhir-akhir ini, kalian nggak boleh memakan
mereka. Aku akan melaporkan ini ke Glen."
Foreshadowing: Rune "Kalau ada yang tahu kamu manusia, mereka akan langsung membunuhmu."; forum
"ke ranjang kematianmu" / "mati mungkin wkwk" / "nggak aktif karena mati wkwk"; Lacie "Putri mereka
berada di bus yang langsung menuju kematian yang pasti."
Confirmed: soul detection, regulated/reportable consumption, torso dissection extraction, numbered
subjects, Glen authority in alternate 1-4. Interpretation: ritual system + soul regulations +
facility probably one harvesting/research apparatus; council operating all three unproven.
Unavailable: extracted soul use, regulation issuer, Glen identity/rank, facility still officially
operating, subject scarcity reason.

### 5. Facility records deliberately erased; lower levels classified prisoners/training

Revelation: archives (`events_Ch1_Facility_B2F_Archives.po`): "Rak buku dengan sangat sedikit buku
yang tersisa. Semua halamannya kosong." / "Semua halamannya kosong, tapi kamu bisa melihat garis
samar beberapa huruf." / "(Apa semua buku ini sudah dihapus... dengan cara tertentu?)" / "Seseorang
nggak mau meninggalkan jejak apa pun di sini." Lab board wiped, sticky notes with strange symbols.
Rune (`events_Ch1_Facility_Main_Hall.po`): "Entahlah!" / "Tapi tidak ada yang datang ke sini selama
ratusan tahun." B3 cells (`events_Ch1_Facility_B3F_East.po`): "Klasifikasi: G8. Potensi: Meragukan.
Pelatihan terhenti." / "Meminta pemasangan medan anti-distorsi." / "Klasifikasi: G11. Potensi:
Tinggi. Pelatihan berlangsung." Spider/Miss Knives confined after illusion: "Tetangga selku
membuatku terhibur." / "Maksudmu Miss Knives...?" / "Keadaannya pernah jauh lebih baik." / "Tapi dia
akan baik-baik saja. Dia seperti laba-laba." / "Setelah beberapa waktu, dia akan membuat jaring baru
dan menjerat semua orang lagi."
Foreshadowing: chart room (`events_Ch1_Facility_B2F_ChartRoom.po`): security screens, maze-like
overlapping layout, "Peta ini nggak masuk akal sama sekali."; sticky note on camera, "Seseorang
nggak mau dimata-matai."
Confirmed: erasure, classified training/assessment, Spider/Miss Knives caged, Miss Knives expected
to rebuild trap. Interpretation: abandoned/sealed after crisis/purge/cover-up; Rune's hundreds of
years approximate/mistaken/ordinary visitors only. Unavailable: eraser/when/why abandoned, G8/G11
meaning, trainees, anti-distortion field, who confined Spider/Miss Knives.

### 6. Primals distinct; something in facility killing them

Revelation: Sai (`events_Ch1_Facility_B2F_Lab.po`): "Entahlah. Mereka menyebutnya iblis primal." /
"Yah, kalau semua makhluk meriah yang kamu temui itu kamu anggap ‘iblis’..." / "…maka yang seperti
bayangan itu adalah ‘iblis primal’." / "Aku tahu mereka akan membunuh apa pun yang berpapasan dengan
mereka." / "Berbeda dengan iblis lain, yang kebanyakan hanya membunuhmu kalau kamu manusia."
Locked entrance: "Karena insiden primal baru-baru ini, kami meminta warga yang cukup bodoh untuk
masuk agar menutup gerbang di belakang kalian." Note (`events_Ch1_Global.po`): "Mereka menguncinya
karena serangan primal, keadaan mulai lepas kendali." Dead primals (`events_Ch1_Facility_Main_Hall.po`):
"(Benda itu mati...?)" / "Satu lagi..?" / "Itu jadi dua." / "(Apa yang membunuhnya...?)" / "Kamu
merasa ada polanya, atau cuma aku?"
Foreshadowing: Rune monster/light/hide warnings; Marzie grave (`events_Ch1_Forest_Grave.po`): "Sudah
5 tahun sejak kepergianmu." / "Aku hanya bisa terus memperingatkan semua orang, dan berharap situs
terkunci itu tidak memakan korban lagi." / "Hutan ini sudah tenang selama beberapa tahun terakhir."
Confirmed: shadow-like, distinct, indiscriminate; recent incident locked site; at least two dead in
facility. Interpretation: something connected to Lacie/Sai/facility/unseen actor may kill primals;
cause unidentified. Unavailable: primal nature/origin/natural vs created, killer, Marzie's companion.

### 7. Lacie cursed not possessed; aura repels, masks humanity, resembles feared unnamed person

Revelation: Rune diagnosis/smell/refusal (Q1/Q2). Lacie (`events_Ch1_Global.po`): "Mungkin aku...
kerasukan." / "Tidak... aku pasti entah kerasukan atau terkutuk." / "Sudah begini sejak aku kecil." /
"Itu membuat orang lari dariku, membuat mereka membenciku." / "Rasanya seperti... berada di dekatku
saja membuat orang tegang dan agresif." / "Tapi.. aku tahu pasti dulu nggak selalu begini." /
"Sesuatu pasti berubah di suatu titik." Hiro exception: "Kakakku satu-satunya yang selalu ada
untukku." / "Tapi entah bagaimana dia nggak pernah goyah." Prisoner under Red's house
(`events_Ch1_Red_B1F.po`): "Kamu jelas manusia dengan aura aneh." / "Hanya aku iblis yang bisa memberi
kutukan dan tetap HIDUP." / "Iblis mana pun bisa mengutuk seseorang di napas terakhirnya." / "Tapi aku
bisa memberi seribu kutukan, tanpa akibat apa pun." / "Bukan aku yang mengutukmu."
Foreshadowing: café aura reactions incl. "Pergi pergi, sebelum dia mengutuk kita atau semacamnya!";
Hiro isolation lines; bus disappearance framing.
Confirmed: childhood change, threatening aura, fear/hostility/avoidance by people/animals, demons
difficulty recognising human, Rune calls curse, prisoner denies placing it. Interpretation: smell/
aura probably resembles Lilith's (Rune refusal + Miss Knives Lilith reaction) — strongly suggested,
not explicit; if ordinary demon cursed her, prisoner's rule implies that demon died, but six
blessings show other mechanisms may exist. Unavailable: curser/when/why, Lilith direct involvement,
Hiro resistance, Red cure/price.

### 8. Sai not ordinary human/demon, repeated rituals, singing burning female presence

Revelation: Rune (`events_Ch1_Facility_Main_Hall.po`): "Apa dia iblis?" / "Dia bukan!" / "Meskipun ada
sesuatu yang berbeda darinya." / "Sama seperti kamu, Nona Lacie, aku tidak langsung bisa tahu kalau
dia manusia." / "Biasanya aku bisa menciumnya dari cukup jauh!" Sai (`events_Ch1_Global.po`): "Ah,
iya. Aku melakukan banyak ritual ini untuk membunuh waktu." / "Aku kaget kamu belum mati." / "Kamu
tahu kata orang, orang bodoh nggak akan mati!" Aura: "Iya, kamu benar. Kamu punya aura aneh yang
mengancam. Rasanya berbahaya." / "Nggak menggangguku." / "Nggak. Kurasa aku pernah merasakan yang
lebih buruk." Room excludes him (`events_Ch1_Facility_B1F_PrivateRoom_C.po`): "Aku tersetrum, seperti
ada sesuatu yang menahanku di luar." / "(Tapi aneh. Kenapa dia nggak bisa masuk?)" Headache
(`events_Ch1_Facility_B2F_CouncilRoom.po`): "Ya. Aku cuma punya sakit kepala terus-menerus yang
mengikutiku ke mana-mana." Alternate Ending 1-12 (`events_Ch1_Ending_12.po`): "Sai tidak bergerak." /
"Dia kembali..... Dia kembali." / "Dia bernyanyi di telingaku....." / "Bernyanyi terus....." /
"Bersenandung..." / "Terbakar..." / "Oh tidak... terbakar...."
Foreshadowing: silent hooded bus passenger (`events_Ch1_Bus_B.po`); salt knowledge "Dan, kalau aku
iblis, menurutmu garam meja akan menghentikanku?" / "Itu konyol. Garam nggak berpengaruh."; primal
recognition "Kamu nggak mau berpapasan dengan benda itu." / "Lebih baik sembunyi di sini."
Confirmed: not demon per Rune, not straightforwardly human-smelling, many rituals claimed, aura
doesn't repel, room repels, persistent headache, alternate ending singing/burning she. Interpretation:
cursed/altered/partly nonhuman/connected Lilith or Miss Knives; fire/singing invites connection,
unconfirmed which figure. Unavailable: species/origin/age/motive/ritual reason, singer identity,
Kasaju_86 or prologue hooded figure identity.

### 9. Miss Knives blind human girl; six blessings = curse; house illusion of desire/memory

Revelation: Spider (`events_Ch1_MK_Wisteria.po`): "Nggak ada yang kamu lihat ini nyata." / "Miss
Knives adalah kasus yang aneh." / "Dia menciptakan tempat ini dari keinginannya sendiri." / "Tapi
rumahnya sebenarnya nggak ada." / "Jadi... ini ilusi?" / "Sampai batas tertentu, ya." / "Miss Knives
hanya melihat apa yang ingin dia lihat." / "Jadi dia melihatmu sebagai... laba-laba kecil di
dinding?" / "Kelihatannya begitu." Escape: "Kamu harus menghancurkan ilusinya." / "Ingatkan dia siapa
dirinya." / "Atau lebih tepatnya... siapa dia bukan." / "Benda-benda itu kelihatannya punya semacam
hubungan dengan ingatannya." Blessing 1 sight: "Aku buta sejak bayi, jadi orang tuaku berpikir untuk
membuangku." / "Berkah pertama mengubah jalan hidupku." / "Aku bangun suatu pagi dan aku bisa
melihat." Blessing 2 sketchbook: "Berkah kedua datang sebagai hadiah." / distorted black portraits
she doesn't remember drawing, new each morning. Blessing 3 mother healed then burned: "Berkah ketiga
itu datang sebagai kejutan bagi semua orang di desa." / "Pagi setelah doaku, ibuku sudah bangun dari
tempat tidur, dan memasak." / "Mereka membawa ibuku. Mereka menyebutnya penyihir." / "Keesokan
harinya, ibuku dibakar di tiang pancang." Blessing 4 boy's leg: "Berkah keempat adalah sesuatu yang
nggak akan pernah kuharapkan." / "Kaki kanan anak laki-laki itu terpelintir hampir 360 derajat,
seolah itu semacam sihir jahat dari mimpi buruk." Iris betrayal/knife: "A-aku... aku menceritakan
semuanya kepada ayahku..." / "Aku nggak tahu dia akan membunuh ayahmu... dan... dan kamu..." / "Tolong
ambil pisau ini..." / "T-tolong... tolong gunakan ini... sebelum mereka membunuhmu." / "Kamu memintaku
bunuh diri..?" Blessing 6 execution fire reversed (`events_Ch1_Global.po`): "Enam berkah membentuk
kutukan." / "Apa aku dikutuk?" / "Karena... saat itu..." / "Aku menerima berkah keenamku." / "Semua
orang terbakar." / "Satu-satunya tempat yang nggak dicapai api adalah tanah tempatku berdiri." Eye
removal attempt: "Semua kemalangan ini... Semuanya dimulai setelah penglihatanku kembali." / "Mata apa
ini?" / "Ini bukan... mataku!" / "Aku menusuk dan terus menusuk. Aku bertekad mencopotnya." / "Aku
menusuk sampai aku berhenti melihat." Narrator: "Enam berkah membentuk sebuah kutukan."
Foreshadowing: eye/portrait saturation (`events_Ch1_MK_B1F_Hallway.po` one-eyed, flower-eye, big-eye
portraits); stress room stake with black knives (`events_Ch1_MK_StressRoom.po`); first reaction
(`events_Ch1_Global.po`): "Hm..?.... Bau......" / "…Lilith?...Tidak...." / "…Bukan kamu lagi..." /
"Setiap kali aku mencoba merasa damai..." / "KAU MENGHANCURKAN SEGALANYA!!!"; library books
(`events_Ch1_MK_Library.po`): "Dia nggak mampu berpikir koheren sama sekali." / "Kita cuma
membuang-buang jiwa untuknya." / "Besok, Glen akan menghentikan tes-tesmu." / "Eksperimen ke-36 juga
gagal." / "Iblis nggak berguna, NGGAK BERGUNA. KITA MEMBUANG-BUANG WAKTU!"
Confirmed: blind human origin; sight/sketchbook/mother healing/boy injury/Iris knife/execution fire
as six blessings forming curse; house illusion shaped by wanting to see; memory objects break it.
Interpretation: library passages probably facility experiments on Miss Knives under Glen (later caged,
Spider neighbour) — subject unnamed, inference; blessing-giver may be Lilith, unnamed. Unavailable:
human name, giver, survival of eye stabbing, demon transformation, Iris fate, Glen testing reason,
Red visits, mistaken vs real recognition of Lacie.

### 10. Chapter 1 does not cure Lacie or reach Red; Paper Lily exit, quest unfinished

Revelation: Red absent long (`events_Ch1_Forest_Red.po`); lighthouse redirect; fog miss → facility
(`events_Ch1_Facility_Main_Hall.po`); explicit incompletion (`events_Ch1_Global.po`): "Aku hanya...
belum menyelesaikan apa pun." / "Aku nggak menemukan Red, aku bahkan nggak menemukan mercusuarnya."
Sai: "Kamu masih punya waktu." / "Kamu belum mati." Exit ritual (`events_Ch1_Garden_ExitRitual.po`)
paper lily substitution, white-light door; farewell brief.
Foreshadowing: return doorknob bought via forum, suspected scam, Hiro reassurance
(`events_Ch1_Global.po`): "Di situlah aku memesan ${item:ch1.doorknob_return}-ku." / "Katanya aku bisa
menggunakannya untuk pulang setelah melakukan ritual." / "Kemungkinan besar ini penipuan, tapi..." /
"…kalau untuk menenangkan Hiro, penipuan pun nggak apa-apa." Instructions recalled
(`events_Ch1_Facility_Main_Hall.po`): "Gagang pintu itu... Saat aku menerimanya lewat surat, ada
instruksinya. Hampir seperti ritual." / "Instruksinya melibatkan melipat surat ritualku menjadi lili
origami, dan meletakkannya di semacam vas." / "Penting sekali kamu belajar cara melipatnya, kalau
tidak, kamu akan menyesal." Sai list advice foreshadows future choice.
Confirmed: no Red, no lighthouse, not cured Ch1; substitution opens white-light door; true ending
separates Lacie/Sai farewell. Interpretation: escape + decision to continue living, not curse
resolution; paper lily substitute/offering satisfying door, rule unexplained. Unavailable: door
destination, home unchanged, Sai follow, seller, why paper lily required, future obligation.

### Mysteries NOT revelations yet

Lilith identity/relations; Lacie curser/childhood incident/Hiro resistance; Red identity/location/
price/cure, lighthouse/owner; Sai nature/motive/singer/headache/survival; Kat sought person/Annie/
hooded/"Kat kecil"; council purpose/guardians/stones/overthrow; Glen/experiments/G-classifications/
anti-distortion/Miss Knives testing; primal origin/facility killer; Spider true form/origin (name
given by Lacie, appearance shaped by Miss Knives perception); caged prisoner under Red's house name/
imprisonment reason; Marzie/grave occupant beyond five-year death; Lacie black dream/wardrobe/family
incident alluded by café strangers; return seller/cursed-door rules/one-way/broken lighthouse
doorknob; whether breaking rules always safer (statistics dramatic, trap rules/compiler unidentified).

---

## Q5. Every major ending separately

Inventory found by searching Ending/ExitRitual/Death filenames, Dead End/True End/Jalan Buntu/Akhir
Sejati, K1–K8, 1-1–1-13, ending/death terms, msgctxt ending/death. No literal "Game Over" msgstr.
Exact gameplay triggers generally unavailable from .po (flags/timers/items/transitions absent);
choices quoted where text confirms them.

Prologue: K1 Akhir Sejati Rasa Penasaran Membunuh Kat; K2 Kat Ciut; K3 Spiral Akademik; K4 Lupakan
Saja Selamanya; K5 Satu Kelompok Habis; K6 Gunting-gunting; K7 Malam Bareng Para Gadis; K8 Caraku
Sendiri. Chapter 1: 1-1 Akhir Sejati Melawan Segala Rintangan; 1-2 Garam untuk Memasak; 1-3
Jalan-jalan dalam Gelap; 1-4 Dibawa Pergi; 1-5 Menjadi Camilan; 1-6 Bumi, Telan Aku; 1-7 Fana yang
Diabadikan; 1-8 Bagian dari Duniamu; 1-9 Keraguan; 1-10 Kelebihan Sensorik; 1-11 Petualangan Sial
di Laut Dalam; 1-12 Yang Dipertaruhkan; 1-13 Boneka Binatang.

### Prologue endings

**K1 — Akhir Sejati K1 - Rasa Penasaran Membunuh Kat** (`prologue.po`, `events_Prologue_Global.po`,
`events_Prologue_Garden.po`). Ritual instructions: three rooms, twelve candles, chalk, rune, hair;
"5) Nyalakan lilin & tunggu setidaknya 5 menit" / "6) Bakar sejumput rambut di salah satu lilin" /
"7) Tiup semua lilin sampai padam" / "8) Tutup matamu dan hitung sampai 100". Solo success: "Jadi...
aku... membuka mata?" / "Ini... berhasil?" / "Berhasil!! Aku tidak percaya!" / "Tapi... aku di mana?"
/ "Ini... lorong? Jelas bukan sekolah." Garden unnamed speaker variants: "Aku tidak bisa mencegahmu
datang ke sini." / "AKU SENDIRI YANG AKAN MEMBUNUHMU" / "...begitulah cara dunia kami bekerja." —
or "Jawaban yang kamu cari bukan milikmu untuk diambil," / "Kamu belum siap mengetahui kebenaran..."
/ "KAMU AKAN DIBUNUH". Credits: "Yang baru kamu mainkan adalah prolog Paper Lily, proyek yang lebih
besar yang sedang kami kerjakan." Characters: Kat; unnamed Garden speaker; Saki/Juli/Kaya not shown
completing solo sequence. Confirmed: ritual completed, non-school place, lethal warning.
Interpretation: title pun curiosity/cat; text does not literally confirm Kat dies. Unavailable:
solo/Garden flower/warning variant flags, fate after credits.

**K2 — Jalan Buntu K2 - Kat Ciut** (`events_Prologue_Global.po`, possibly Hallway exit choice).
Choice (`events_Prologue_Hallway.po`): "Menyerah dan pulang?" / "Ya, ini menakutkan" / "Tidak, ayo
selesaikan ini". Epilogue singular: "Malam itu... aku ciut, kurasa." / "Aku pulang tanpa
menyelesaikan ritualnya." / "Meski begitu, aku berencana mencobanya lagi." / "Namun, catatan dan
suratku sama-sama menghilang tanpa jejak." / "Aku mencoba meyakinkan diri bahwa mungkin ritual itu
memang penipuan..." / "Tapi sekarang... bagaimana aku bisa tahu?" Characters: Kat narrator; mother not
in epilogue; others unconfirmed. Confirmed: leaves, intends retry, notes+letter vanish, lasting
uncertainty. Interpretation: solo abandonment; Hallway mapping inferential, unlabelled K2.
Unavailable: exact leaving point vs other abandonment, who removed notes/letter.

**K3 — Jalan Buntu K3 - Spiral Akademik** (`events_Prologue_Ending_K3.po`,
`events_Prologue_Global.po` msgctxt prologue_ending_k3/_pt2). Impossible stairwell: "Tangga ini
benar-benar tidak masuk akal sekarang." / "Gedung ini hanya punya 3 lantai. Aku melewati tangga ini
setiap hari..." / "Aku tidak bisa... sampai ke mana pun..." Sleep/wake same place: "Apa aku sedang
bermimpi sekarang?" / "Besok pagi... seseorang akan membangunkanku." / "Saat aku bangun berikutnya,
aku masih di tempat yang sama." Chalk experiment: "Aku memutuskan membuat percobaan dengan kapur." /
"Secara logika, tanda X ini seharusnya tidak ada di sini kalau aku naik atau turun satu lantai.";
Ending_K3 file only: "Tanda X yang kamu gambar dengan kapur." / "Semoga berhasil..." Result: "Aku...
terjebak..." / "Kurasa malam ini pun aku tidak akan sampai rumah..." / "Maaf, Bu." Characters: Kat;
mother addressed, absent. Confirmed: trapped loop, sleep no escape, apology. Interpretation:
indefinite entrapment/disappearance/death likely, not explicit death/starvation/forever.
Unavailable: sending action, ritual partly completed?, found later?

**K4 — Jalan Buntu K4 - Lupakan Saja Selamanya** (`events_Prologue_Global.po`, possibly Hallway group
choice "Ya, ayo pulang" / "Tidak, ayo tetap di sini"). Epilogue plural: "Dan begitulah, kami pulang
tanpa menyelesaikan ritualnya." / "Entah kenapa, setelah itu aku kehilangan minat." / "Sebagai
gantinya, aku mendapat beberapa orang baru untuk diajak bicara." / "Yah, kurasa ritual itu memang
tidak sepenting itu." Characters: Kat; "kami" unnamed, likely Saki/Juli/Kaya by group routes
(interpretation). Confirmed: group home, no ritual, loses interest, gains people. Interpretation:
socially healthier abandonment vs K2 obsession; title permanent, epilogue only lost interest.
Unavailable: decision point/relationship state, Hallway unlabelled K4.

**K5 — Jalan Buntu K5 - Satu Kelompok Habis** (`events_Prologue_Ending_K5.po`,
`events_Prologue_Global.po`; related unlabelled `events_Prologue_HOD_Death.po`). Voice objects to
group: "Kamu tahu, meski ada aturannya," / "sesekali ada saja orang bodoh yang mengira bisa membawa
satu kelompok utuh." / "Setidaknya aku bisa membuatnya menarik untukmu." / "Tapi sekarang? Lupakan
saja." Corpse discovery: "Jasad Juli yang terpotong-potong." / "Jasad Kaya yang tak bernyawa." /
"Dia nggak pantas mengalami ini..." / "Jasad Saki tanpa kepala." / stone-like desk / "Tunggu...!"
HOD_Death similar: headless Saki, Juli lower body missing, bloody Kaya, "Ini salahku...", Kat tries
leave "Aku bisa... pulang...?" / "Aku tidak mau mati...", voice "Kenapa tidak? Semua orang harus
mencobanya setidaknya sekali.", "Aku tidak bisa... kembali..." Characters: Kat alive discovering;
Juli/Kaya/Saki dead; unnamed voice. Confirmed: group violates rules, three violent deaths, Kat
self-blame in HOD text. Interpretation: party wipe title; Kat death not explicit. Unavailable:
trigger (bringing group/completing/door/other), killer, HOD_Death part of K5/preceding/separate.

**K6 — Jalan Buntu K6 - Gunting-gunting** (`events_Prologue_Global.po` only, no Ending_K6 file).
Group reacts to plant killing/cutting: "Apa yang kamu lakukan...? Ini bagian dari ritualnya?" /
"Kalau ritual ini melibatkan genosida massal tanaman tak berdosa, aku tidak mau ikut-ikutan." /
"Kamu serius mau berkeliling membunuh semua tanaman?" / "Sudah kuduga kamu psikopat..." / "Maaf, Kat,
tapi kami tidak mendaftar untuk ini." / "Jangan khawatir, Kaya, kita pulang sekarang." / "Jangan
bicara dengan kami lagi." Epilogue: "Setelah mereka pergi, aku merasa sedikit bersalah, jadi aku
pulang juga." / "Mungkin aku akan mencoba ritualnya lagi lain kali." / "Lain kali, semoga aku tidak
bertemu siapa pun." Characters: Kat, Kaya addressed, others likely Saki/Juli. Confirmed: companions
abandon over conduct, guilt, home, possible solo retry. Interpretation: excessive cutting/plants
drives group away. Unavailable: count/object threshold, broader snipping counter, later retry.

**K7 — Jalan Buntu K7 - Malam Bareng Para Gadis** (`events_Prologue_Ending_K7_1/2/3.po`, Global
epilogue). Impossible rooms before ritual finished: "Keberadaan ruangan ini... nggak masuk akal." /
"Berdasarkan bentuk sekolahnya, nggak mungkin ada ruangan di sini. Ruangan ini akan melayang di
udara kalau dilihat dari luar." / "Tapi... kita bahkan belum menyelesaikan ritualnya! Apa yang
terjadi?" Distorted supplies: year chalk, left shoes/lighters, dateless calendar, bulb-less lamp,
bottomless trash. Schematics/documents: "Ada skema semacam mesin yang nggak benar-benar kamu pahami."
/ "Nggak tahu... tapi akan kuambil." / "${img:stamp_council} CATATAN PERTEMUAN 176" fragments
division/guardians/stones. Debate: "Jadi... mungkin ritualnya berhasil?" / "Tapi ritualnya belum
selesai." Stranger msgctxt `hoodie`, no name: "Ah, di situ rupanya kamu." / "Yah, ini bukan duniamu,
tepatnya." / "Berhenti, dan pulanglah." / "Kalian semua. Aku serius." / "Kat, kalau kamu terus
melakukan apa yang kamu lakukan, hasilnya tidak akan baik." Kat doesn't know them: "Kamu kenal orang
ini, Kat?" / "Nggak sama sekali." / "Tapi dia sepertinya mengenalmu." Warning: ritual works,
irreversible, lose everything/companions/life, answers unsatisfying. Kat initially: "Kalau berhasil,
maka... aku jelas harus menyelesaikannya." / "Maaf, tapi aku nggak bisa mendengarkan orang ini. Aku
punya alasanku melakukan ini." Companions urge leave; Kat: "Baiklah, ayo pergi." Dream question
deflected: "Apa kamu kebetulan orang yang sama dari mimpiku tadi hari ini?" / "Itu pasti alam bawah
sadar mu yang juga memperingatkanmu." Optional blueprint gift: "Aku menemukan cetak biru aneh ini
beberapa menit lalu." / "Ambil saja." / "Terima kasih." / "Kamu melakukan hal yang benar, Kat. Ayahmu
akan senang." / "Nggak apa-apa menerima hidup yang tersisa untukmu. Jangan hancurkan hidup itu." Kat
postpones only: "Aku akan melewatkan ritualnya." / "Untuk malam ini." / "Itu sudah cukup baik."
Epilogue: leave school, silence, karaoke comfort plan, "(Apa mereka mencoba... menghiburku...?)" /
"(Mungkin... begini lebih baik.)" / "(Setidaknya, aku harus percaya itu.)" Characters: Kat, Saki/
Juli/Kaya, hoodie stranger, father mentioned. Confirmed: unfinished ritual displaces/exposes group,
knowledgeable warning, leave that night, comfort. Interpretation: warned-and-saved contrast K5, not
permanent safety. Unavailable: stranger identity/knowledge, blueprint effect beyond dialogue, later
solo retry.

**K8 — Jalan Buntu K8 - Caraku Sendiri** (`events_Prologue_Global.po` only). Entire explicit
epilogue: "Aku tidak mendengar suara itu lagi." / "Tapi, seberapa pun aku menginginkannya, aku tidak
berteriak minta tolong." / "Seseorang akan datang untukku... pada akhirnya." / "Aku yakin itu."
Characters: Kat; unnamed voice; hypothetical rescuer unconfirmed. Confirmed: refuses screaming,
voice stopped, waits believing rescue. Interpretation: trapped after proceeding alone/refusing help;
title stubborn self-reliance; HOD voice connection unconfirmed. Unavailable: place, voice, refusal
reason, rescue, death.

### Chapter 1 endings

**1-1 — Akhir Sejati 1-1 - Melawan Segala Rintangan** (`ch1.po`, `events_Ch1_Global.po` msgctxt
ch1_ending_1_1.dlg.sai, `events_Ch1_Garden_ExitRitual.po`, `objectives_ch1.po`). Objective/ritual/
white-light door/farewell/credits as Q1 §14. Garment exchange: "Ha! Itu kebesaran banget buat kamu."
/ "Ini... nyaman, kurasa." / "(Kira-kira siapa yang memakai ini.)" Characters: Lacie, Sai confirmed
farewell; ExitRitual companion unnamed there, Sai plausible interpretation. Confirmed: ritual
complete, door open, goodbye, true-end credits, Chapter 2. Interpretation: leaving other world/home/
other side; arrival home not explicitly shown. Unavailable: farewell/door order, companion identity
from that file, destination, Sai fate, Ch2 condition. Related fake exit (`ch1_ending_fake_exit`):
"Aku merasa seperti nggak mencapai apa-apa..." / "Aku harap pintu ini benar-benar membawaku pulang,
setidaknya." / "Saat melewati pintu itu, aku nggak bisa menahan perasaan ada yang salah." / "Apa aku
membuat pilihan yang tepat?" / "Tidak..." / "Belum waktunya." Confirmed door crossing can feel wrong/
rejected; unavailable alternate choice at ExitRitual/earlier/separate, not labelled 1-1/1-9.

**1-2 — Jalan Buntu 1-2 - Garam untuk Memasak** (`events_Ch1_Global.po` msgctxt
ch1_ending_1_2.dlg.lacie; salt in Bedroom_A/items/objectives). Scene: "Aku harap pembalikannya
berhasil..." / "Semoga berhasil... semoga berhasil..." / "...!?" / "Aku merasa seperti mendengar
sesuatu..." / "...! H-Hiro...?!" Instructions: remove red string from phone; "Ambil garam yang banyak,
garam apa saja, dan tuangkan di depan pintu keluar rumahmu (di sisi dalam)." / every exit, windows
no. Objectives salt front/back/garage doors. Item: "Garam Meja" / "\"Untuk memasak dan membuat
kue\". Katanya garam bisa menangkal roh dan semacamnya." Sai mocks elsewhere: table salt won't stop
demon, no holy salt, "Itu konyol. Garam nggak berpengaruh." Characters: Lacie; Hiro possibly heard,
presence/condition unconfirmed; Sai separate scene. Confirmed: reversal attempted, hears something,
reacts Hiro. Interpretation: ordinary salt/missed exit fails reversal, endangers Lacie/Hiro; harm/
possession/summoning unstated. Unavailable: failed condition, final fates.

**1-3 — Jalan Buntu 1-3 - Jalan-jalan dalam Gelap** (title `events_Ch1_BlackPass_Hub.po`; scene
Global msgctxt ch1_ending_1_3.dlg.lacie; BlackPass files). Black mental space: "Aku terus berjalan
tanpa henti melewati ruang hitam di pikiranku." / "Aku nggak khawatir. Aku sudah ke sini puluhan
kali." / "Ini cuma mimpi. Aku selalu bangun." Realisation: long walking, no time tracking, "Sesuatu
di dunia nyata akan membangunkanku, kan?", cannot see hands/anything, no hunger/thirst/sleep/leg
tiredness, sensory loss disturbing, invisible treadmill, "Ahh... bisakah seseorang membangunkanku
sekarang?" / "Siksaan macam apa ini? Nggak ada suara, nggak ada warna, nggak ada bau...!" / pinch no
pain, fragmented "Aku toh / akan / jadi gila", screams "TOLONG!!! TOLOOONG!!!" / "SIAPA PUN,
KELUARKAN AKU DARI SINI! BANGUNKAN AKU!!!" / "AKU NGGAK MAU TINGGAL DI SINI SELAMANYA!!!" / "KUMOHON!
AKU LEBIH BAIK MATI!!!" Hub danger: stairs, black everywhere, "Aku harus bangun atau busnya akan
membawaku pergi!" / "Begitu aku melewati area ini, mimpi ini akan berakhir." Characters: Lacie only.
Confirmed: sensory void trap, time loss, no pain, madness fear, beg wake/die. Interpretation: failed
BlackPass/dream escape, asleep while bus takes her or permanently trapped; bodily death unexplicit.
Unavailable: route/timeout/stairs/other condition, eventual waking.

**1-4 — Jalan Buntu 1-4 - Dibawa Pergi** (Global msgctxt ch1_ending_1_4;
`events_Ch1_Ending_4_ParkingLot.po`, `..._Freezer.po`). Captured/wounded: "Sial, dia bangun." /
"Cepat, buat dia pingsan atau apa kek!" / "(Dadaku...)" / "Dasar bodoh, kamu memukulnya terlalu
keras." / "Aku tahu dia masih hidup, tapi sekarang ada lubang di tubuhnya!" Scream choice Berteriak/
Jangan; "Kamu mencoba berteriak, tapi suaranya nggak keluar. Paru-parumu mungkin rusak." Extraction/
boss/Glen/scarce subjects (Q4 §4). Examination: "Balikkan dia." / "Setidaknya tangannya baik-baik
saja." / "Berikan alatnya padaku." / "Bagus... Dia masih bernapas." / "(Apa itu... dokter...?)" /
"Ayo selesaikan ini." Parking: derelict stacked buses, broken keypad, garage door. Freezer: "Beku di
dalamnya, kamu melihat..." / "...Jari!" / "Tunggu... lengan...? Apa ini... lengan manusia...?" /
"Tertumpuk rapi di dalam kulkas, ada sekitar lima puluh lengan dengan ukuran berbeda, terpotong dari
tubuhnya." Characters: Lacie captured/wounded/bleeding/possible lung damage; ≥2 captors (chara1);
superior/doctor-like unnamed; Glen mentioned absent. Confirmed: subject, extraction preparation,
forbidden eating due scarcity, ~50 severed arms. Interpretation: previous victims, Lacie may be
processed/dismembered; arm removal/death unstated. Unavailable: capture trigger, Ending_4 maps
before/during/escape timing, extraction purpose, final fate.

**1-5 — Jalan Buntu 1-5 - Menjadi Camilan** (Global msgctxt ch1_ending_1_5.dlg.lacie). Snack despite
low hunger, missed flan/macaron/eclair, stale leftovers, energy; "Seperti yang kuduga, ini cuma
keripik kentang biasa." Ingredients/warning: "Daftar bahannya nggak masuk akal." / "Apa yang baru saja
kumakan?" / "\"Perhatian: Akan segera membuat Anda tertidur. Kadang dapat menyebabkan halusinasi dan
sakit kepala.\"" Needs safe place, dizzy, deep dreamless sleep: "Itu tidur paling damai yang pernah
kualami." Wake pain/immobile: "Sakit..." / "(Apa ini halusinasi?!)" / "(Tidak... sakitnya... terlalu
parah...)" / "(Ini... nyata...)" / "(Aku.... nggak bisa... bergerak...)" / "T-...T-tolo..ng...." /
"(Aku nggak bisa... bernapas...)" / "(Aku nggak..... mau... terbangun...)" Characters: Lacie; harmer/
eater unnamed; mother leftovers mention. Confirmed: drugged snack, unsafe sleep, immobilised severe
pain/breathing difficulty. Interpretation: title implies eaten alive incapacitated; eater/death
moment unnamed/unexplicit. Unavailable: snack source/trigger, safe location avoidance, attacker.

**1-6 — Jalan Buntu 1-6 - Bumi, Telan Aku** (Global title only, immediately after 1-5 title; no
unique scene, no other file/msgctxt). Related swallowing lore (`events_Ch1_FairyRing_B1F_Bus.po`,
Global): "Kudengar setelah mereka makan cukup banyak, mereka semacam terbuka dan menelan permukaan!"
/ station+bus swallowed / "Kurasa butuh setidaknya 10 tahun lagi sebelum tempat ini sepenuhnya
tertelen!" Characters: none attached; Lacie presumed victim interpretation. Confirmed: title +
surface-swallowing lore only. Interpretation: swallowed by ground/entity, unconfirmed by scene.
Unavailable: trigger/location/characters/sequence/death/digestion/trapped.

**1-7 — Jalan Buntu 1-7 - Fana yang Diabadikan** (Global; Artist files related unlabelled). Scene:
"Ini..." / "...sempurna." / "Begitu avant-garde." / "Benar-benar tak lekang waktu." / "...Apa aku
harus membuka kembali galerinya?" Characters: unnamed speaker, likely Artist interpretation; Lacie
unnamed in block. Confirmed: unnamed work/object perfect/timeless, gallery reopening considered.
Interpretation: Lacie statue/artwork preserved; object identity/petrification/death vs conscious
unstated. Unavailable: trigger/method/speaker from block/Lacie state.

**1-8 — Jalan Buntu 1-8 - Bagian dari Duniamu** (title Global;
`events_Ch1_Ending_8_Lakeside.po`, `_2.po`, `_Temple.po`; normal Lakeside/objectives). Normal boat
north, paddle, monster guards; note "\"MONSTER ITU\nSUKA DAGING\nBENCI AIR\"". Ending state: "Tidak ada
perahu." / "Hanya merah." / "Kelinci merah." / "Dia tidak bernapas." / crow gone / logs in bloody
water / temple path closed / return gone / trees block. Lakeside_2 tap won't turn, water blood-red.
Temple pipe note, no goldfish in bowl / motionless at bottom, water blood-red. Characters: Lacie
implied; red rabbit dead; goldfish unmoving/absent by state; crow gone; monster referenced, presence
unconfirmed. Confirmed: boat/return gone, temple sealed, blood-red water, animals dead/missing,
trapped transformed lakeside. Interpretation: becomes part of world/place; death/transformation/
drowning/eaten unstated. Unavailable: trigger (feeding/water/meat/wait/other), final fate.

**1-9 — Jalan Buntu 1-9 - Keraguan** (Global). Short scene: "A-apa?" / "...Bagaimana ini bisa
terjadi? Belum selama itu..." / "Apa ini... apa ini benar-benar dia?" / "Mungkin aku harus keluar dari
sini, tempat ini mungkin berbahaya." / "Apa itu?" / "I-ini...!" Characters: unnamed speaker likely
Lacie interpretation; "dia"/"itu" identities unavailable. Confirmed: unexpected someone/something,
identity doubt, danger/leave consideration, reaction. Interpretation: hesitation/doubt at critical
moment causes outcome; person/object/choice/consequence unidentified. Distinction: fake-exit door
doubt labelled ch1_ending_fake_exit, not 1-9, do not assign. Unavailable: trigger/identities/
location/fate.

**1-10 — Jalan Buntu 1-10 - Kelebihan Sensorik** (Global msgctxt lacie/sai). Block: "..." / "H-Hei!
Ada apa!?" / "Bangun!" / "Apa-apaan ini!?" / "Hei, bangun! Hei!" / ".........." / "Sialan." Sai long
silence. Characters confirmed Lacie+Sai, Sai unresponsive. Confirmed: collapse/unresponsive, wake
attempts, frustration/alarm. Interpretation: sensory overload incapacitation; stimulus light/sound/
smell/magic/other unidentified, permanent injury/death unconfirmed. Unavailable: trigger/stimulus/
location/recovery/Lacie capture/death after.

**1-11 — Jalan Buntu 1-11 - Petualangan Sial di Laut Dalam** (Global msgctxt lacie/sai). Flooding
elevator: splashing, drained? B4F flooded? Cannot press up. Exit search: "Seperti... jalan keluar?
Sesuatu yang bisa dibuka?" / "Kalau begitu... kita mungkin benar-benar akan mati di sini." Sai plan
wait fill, float to ceiling exit: "Mungkin ada jalan keluar di langit-langit." / "Kalau kita menunggu
sampai liftnya penuh air, mungkin kita bisa mengapung naik dan membukanya." Cold wait, panels immovable:
"Bisa cek langit-langitnya sekarang?" / "Beberapa panelnya seharusnya bisa dilepas." / "Nggak bisa."
/ "Panelnya nggak bergeser sedikit pun." / "Ya, sudah kupukul sekeras yang kubisa." / "Jadi...
selanjutnya apa?" / "...Nggak ada selanjutnya, ya..." Narration: "Saat itu, pikiranku kosong." / "Rasa
takut benar-benar akan mati tiba-tiba menguasaiku." / "Dan tenggelam... mungkin cara mati yang paling
buruk." / "Apa yang terjadi setelah itu..." / "Lebih baik dilupakan." Characters Lacie+Sai confirmed.
Confirmed: trapped flooding elevator, ceiling plan fails, drowning anticipated. Interpretation: both
drown, strongly implied, not literal "kami tenggelam"/bodies. Unavailable: trigger timing/drain/
descent/other, Sai death timing.

**1-12 — Jalan Buntu 1-12 - Yang Dipertaruhkan** (title Global; `events_Ch1_Ending_12.po`; lead-in
MK Livingroom msgctxt event_ending_12.dlg.lacie). Burn choices knife/leg/sketchbook/mirror/cold
compress; illusion literal collapse, painting eyes, order doubt, door gone, fall/injuries, Sai landed
hard, Lacie go first/return promise (Q1 §13). Ending_12: "Kamu yakin kamu akan baik-baik saja?" /
"Ya, yakin!" / "Sehat walafiat." / "Santai saja, nggak usah buru-buru." / "Maksudku... bukannya aku
kehabisan darah atau apa." / "(Aku harus cepat menemukan jalan keluar.)" Then "Sai tidak bergerak."
/ singing/burning she, laughter, "Terbakar." Characters: Lacie, Sai injured/immobile, unnamed dia;
Miss Knives plausible interpretation, unnamed in Ending_12. Confirmed: collapse, door gone, injuries,
Sai cannot move normally, Lacie seeks exit alone, Sai unmoving with singing/burning described.
Interpretation: Sai dying/possessed/burned/taken, Lacie trapped; deaths unexplicit. Unavailable:
wrong order/leaving too long/no return/other trigger, singer identity, final fates.

**1-13 — Jalan Buntu 1-13 - Boneka Binatang** (Global; related event_ending_13_primals Facility Main
Hall). Legless mismatched rabbit toy: "Mainan itu memang selalu ada di sana?" / "Apa itu, beruang atau
semacamnya?" / "Itu kelinci." / "...Atau setidaknya itu yang coba ditampilkannya." / "Itu makhluk
mengerikan." / "Dia nggak punya kaki!" / "Kurasa kamu nggak seharusnya menyentuh-" Third party to
creature with mouthful: "Di situ rupanya! Sudah selesai bersih-bersih?" / "Apa itu di mulutmu?" /
"Ludahkan!" / "Anak pintar!" / "Ugh... benda apa ini?" / "Sudah nggak bisa dikenali lagi, kamu selalu
membuat makananmu berantakan." / "Aku nggak bisa makan sampah ini, ambil saja lagi." / "Tapi cepat,
atau aku pergi tanpamu!" / "Sial, tempat ini masih membuatku merinding." Primals scene: blocked door
new, dead primal, second, pattern question, Lacie+Sai msgctxt. Characters: Lacie/Sai in primals
scene; creature/handler unnamed; dead primals; rabbit toy. Confirmed: touching/approaching toy
dangerous, creature chewed unrecognisable thing, dead primals pattern. Interpretation: Lacie/Sai
eaten/mauled/transformed stuffed-like; mouth contents/victim unidentified. Unavailable: trigger,
creature/handler, victim, rabbit transformed/lure/warning.

### Mechanical death/game-over text (not numbered endings)

MK death retry (`events_Ch1_Global.po` msgctxt ch1_death_mk_pt1/pt2/pt3): each "Coba Lagi?" / "Coba
Lagi" / "Lewati" / "Menyerah". Same in `events_Ch1_Forest_Red.po`, `events_Ch1_MK_Chase_Painting.po`;
core generic retry/give up/reset. Fatal mistake (Global): "Kamu membuat kesalahan fatal. Silakan coba
lagi." / "Lanjutkan" / "Akhiri Permainan". Confirmed UI; hazards/mistakes unavailable from entries.
Fairy-ring digestion (`events_Ch1_Forest_Center.po` misc_fairyring_death): trapped wet constricting,
scissors escape "Maaf, tapi aku nggak merasa ingin dimakan hari ini." / bucket-list joke; no escape:
"Nggak bisa... Aku nggak bisa melakukan apa-apa..." / "Apa aku akan mati... di dalam benda ini?" /
"Nggak akan ada yang menemukan mayatku..." / digestion burning skin/gas, "Kayaknya sejak aku melangkah
ke lingkaran itu, nasibku sudah ditentukan." Confirmed digestive organism trap, scissors escape;
interpretation digested alive without sharp tool; numbered mapping unavailable, msgctxt misc not 1-6.

### Q5 overall conclusions

Prologue structure clear: K1 solo true; K2/K4/K6/K7 abandonment/rescue; K3/K8 entrapment; K5 group
catastrophe. K7 most dramatised alternative, confirms ritual, hoodie, council/guardian/stone lore,
father, completion cost. Ch1 true end ExitRitual+farewell+credits, arrival home unexplicit. Several
Ch1 dead ends abrupt/incomplete in localisation, especially 1-6/1-9; titles imply more than scenes
confirm. Named Ending files not always whole ending (K3 chalk only; K5 corpses, voice Global;
K7_1-3 full; Ending_4 exploration, capture Global; Ending_8 state, title Global; Ending_12 injured
Sai, lead-in MK Livingroom). Exact triggers generally unavailable.

---

## Overall audit judgment

Evidence supports detailed comprehension of Lacie's Chapter 1 arc, Rune relationship, literal symbol
functions, major revelations with foreshadowing, and ending inventory — with explicit limits:
speaker attribution contextual, play order/triggers not in .po, optional/alternate branches separated,
Chapter 2 and core mysteries (Lilith, curser, Red, Sai, Kat search, council, Glen, primals) unresolved
in staged text. Earlier brief answers overstated some points (e.g. Rune as guide without bounds,
ending as resolution); corrected position: Lacie not cured, Red/lighthouse unreached, Rune trusted
but bounded/ambiguous, symbols literal-first, many dead ends abrupt with unavailable triggers/fates.
No external sources used. No project files modified; this report is the only file created.
