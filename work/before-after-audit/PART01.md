# Paper Lily audit before/after — Part 1/8 (#1–#24 of 183)

Current = before the double-check audit fix. Proposed = after, already staged. Alternative for every item = revert to Current (say the #).

## 1. Critical meaning fixes

### #1 — events_Ch1_BlackPass_Classroom.po#38

**Issue:** Meaning: nggak sengaja = accidentally; EN says she does NOT do it on purpose (habitual intent was reversed).

**Context:**
- Before EN: You cause nothing but ruin everywhere you go!
- Before ID (staged): Kamu cuma membawa kehancuran ke mana pun kamu pergi!
- After EN: Maybe you SHOULD do something...
- After ID (staged): Mungkin kamu HARUS melakukan sesuatu...

- **EN:** I-I'm sorry... I'm really sorry... I don't do it on purpose... I didn't do anything...
- **Current (before):** M-maaf... Aku benar-benar minta maaf... Aku nggak sengaja melakukannya... Aku nggak melakukan apa-apa...
- **Proposed (after, staged):** M-maaf... Aku benar-benar minta maaf... Aku nggak melakukannya dengan sengaja... Aku nggak melakukan apa-apa...
- **Alternative:** — (revert to Current if you disagree)

### #2 — events_Ch1_Facility_B2F_Bathroom.po#18

**Issue:** Meaning: 'killed it' object was unclear; clarified as draining the battery.

**Context:**
- Before EN: Oh... I'm out of battery.
- Before ID (staged): Oh... bateraiku habis.
- After EN: ...Oh well.
- After ID (staged): ...Ya sudah.

- **EN:** That's not good... I suppose using it as a flashlight killed it.
- **Current (before):** Gawat... Kayaknya memakainya sebagai senter menghabiskannya.
- **Proposed (after, staged):** Gawat... Kayaknya memakainya sebagai senter menghabiskan baterainya.
- **Alternative:** — (revert to Current if you disagree)

### #3 — events_Ch1_Facility_B2F_Lab.po#16

**Issue:** Meaning: crosses their path is not the same as blocks their way; primal behaviour was misdescribed.

**Context:**
- Before EN: Not much.
- Before ID (staged): Nggak banyak.
- After EN: Contrary to other demons, which will mostly only kill you if you're human.
- After ID (staged): Berbeda dengan iblis lain, yang kebanyakan hanya membunuhmu kalau kamu manusia.

- **EN:** I know they'll kill whatever crosses their path.
- **Current (before):** Aku tahu mereka akan membunuh apa pun yang menghalangi jalan mereka.
- **Proposed (after, staged):** Aku tahu mereka akan membunuh apa pun yang berpapasan dengan mereka.
- **Alternative:** — (revert to Current if you disagree)

### #4 — events_Ch1_Facility_Main_Hall.po#24

**Issue:** Meaning: 'Do you?' (must you swim) was misread as 'Haruskah?'; Rune register also fixed here.

**Context:**
- Before EN: Do I have to swim...?
- Before ID (staged): Apa aku harus berenang...?
- After EN: Sigh...
- After ID (staged): Haaah...

- **EN:** Do you? I wonder!
- **Current (before):** Haruskah? Saya penasaran!
- **Proposed (after, staged):** Masa sih? Aku juga penasaran!
- **Alternative:** — (revert to Current if you disagree)

### #5 — events_Ch1_FairyRing_B1F_Entrance.po#83

**Issue:** Meaning: singular they (Aoi, gender unknown) was plural 'mereka'; Indonesian 'dia' is already neutral.

**Context:**
- Before EN: (It's probably a bad idea, but...)
- Before ID (staged): (Ini mungkin ide buruk, tapi...)
- After EN: (Maybe it's best not to be alone in this place.)
- After ID (staged): (Mungkin sebaiknya nggak sendirian di tempat ini.)

- **EN:** (This... boy... or girl? They don't seem dangerous.)
- **Current (before):** (Anak ini... laki-laki atau perempuan? Mereka nggak kelihatan berbahaya.)
- **Proposed (after, staged):** (Anak ini... laki-laki atau perempuan? Dia nggak kelihatan berbahaya.)
- **Alternative:** — (revert to Current if you disagree)

### #6 — events_Ch1_Forest_Bus_Stop.po#0

**Issue:** Meaning: the street loops/repeats, it does not go around in circles.

**Context:**
- Before: — (start/end of file)
- After EN: A bus stop sign.
- After ID (staged): Papan tanda halte bus.

- **EN:** (The street is clearly looping. There's little point in running around like this.)
- **Current (before):** (Jalannya jelas berputar-putar. Nggak ada gunanya berlari-lari seperti ini.)
- **Proposed (after, staged):** (Jalan ini jelas berulang terus. Nggak ada gunanya berlari-lari seperti ini.)
- **Alternative:** — (revert to Current if you disagree)

### #7 — events_Ch1_Forest_Grave.po#11

**Issue:** Meaning: past counterfactual 'would I have been able' was flattened to present ability.

**Context:**
- Before EN: I often wonder if things would have been different, had I been with you.
- Before ID (staged): Aku sering bertanya-tanya apakah semuanya akan berbeda, seandainya aku bersamamu waktu itu.
- After EN: Would I have died in your place?
- After ID (staged): Akankah aku mati menggantikanmu?

- **EN:** Would I have been able to protect you?
- **Current (before):** Bisakah aku melindungimu?
- **Proposed (after, staged):** Apa dulu aku bisa melindungimu?
- **Alternative:** — (revert to Current if you disagree)

### #8 — events_Ch1_Global.po#896

**Issue:** Meaning: predicate 'be [moths]' was dropped; current read as 'we won't live long'.

**Context:**
- Before EN: You're all moths?
- Before ID (staged): Kalian semua ngengat?
- After EN: UGH WILL YOU AT LEAST SHUT THE HELL UP WHILE I'M TALKING!?
- After ID (staged): UGH BISA NGGAK KAU DIAM SETIDAKNYA SAAT AKU BICARA!?

- **EN:** We won't be for long because this obnoxious brat is going to make me kill myself.
- **Current (before):** Kami nggak akan lama lagi karena bocah menyebalkan ini akan membuatku bunuh diri.
- **Proposed (after, staged):** Kami nggak akan jadi ngengat lama-lama, soalnya bocah menyebalkan ini akan membuatku bunuh diri.
- **Alternative:** — (revert to Current if you disagree)

### #9 — events_Ch1_MK_Wisteria.po#232

**Issue:** Relationship: Iris to a friend — mencintai reads romantic; sayang is platonic affection.

**Context:**
- Before EN: What's going on?
- Before ID (staged): Ada apa ini?
- After EN: You're better off doing it this way..!
- After ID (staged): Kamu lebih baik melakukannya dengan cara ini..!

- **EN:** I-I love you and... father said burning is slow and painful...!!
- **Current (before):** A-aku mencintaimu dan... ayah bilang dibakar itu lambat dan menyakitkan...!!
- **Proposed (after, staged):** A-aku sayang kamu dan... ayah bilang dibakar itu lambat dan menyakitkan...!!
- **Alternative:** — (revert to Current if you disagree)

### #10 — events_Ch1_MK_Wisteria.po#256

**Issue:** Relationship: parents' love is menyayangi, not romantic mencintai.

**Context:**
- Before EN: "A blind child cannot help the family" they said. "Especially not a girl."
- Before ID (staged): "Anak buta nggak bisa membantu keluarga," kata mereka. "Apalagi anak perempuan."
- After EN: Right now, I manage just fine.
- After ID (staged): Sekarang, aku baik-baik saja.

- **EN:** But my mother says they loved me so much that they wanted to give me a chance.
- **Current (before):** Tapi ibuku bilang mereka sangat mencintaiku sampai mereka ingin memberiku kesempatan.
- **Proposed (after, staged):** Tapi ibuku bilang mereka sangat menyayangiku sampai mereka ingin memberiku kesempatan.
- **Alternative:** — (revert to Current if you disagree)

### #11 — events_Ch1_MK_Wisteria.po#267

**Issue:** Meaning: subject/purpose was lost and the line was ungrammatical.

**Context:**
- Before EN: If there's one thing I wanted...
- Before ID (staged): Kalau ada satu hal yang kuinginkan...
- After EN: The [color=#90EE90]first blessing[/color] changed the course of my life.
- After ID (staged): [color=#90EE90]Berkah pertama[/color] mengubah jalan hidupku.

- **EN:** It was just to be able to see her.
- **Current (before):** Itu hanya bisa melihatnya.
- **Proposed (after, staged):** Semua itu hanya agar aku bisa melihatnya.
- **Alternative:** — (revert to Current if you disagree)

### #12 — objectives_prologue.po#41

**Issue:** Meaning: 'loop' is a repeating cycle, not a circle (lingkaran).

**Context:**
- Before EN: Test your theory
- Before ID (staged): Uji teorimu
- After: — (start/end of file)

- **EN:** If I'm really trapped in a loop, then the X will still be there when I go up or down. But that couldn't be the case... right?
- **Current (before):** Kalau aku benar-benar terjebak dalam lingkaran, tanda X itu akan tetap ada saat aku naik atau turun. Tapi itu nggak mungkin... kan?
- **Proposed (after, staged):** Kalau aku benar-benar terjebak dalam perulangan, tanda X itu akan tetap ada saat aku naik atau turun. Tapi itu nggak mungkin... kan?
- **Alternative:** — (revert to Current if you disagree)

## 2. Terminology unification

### #13 — ch1.po#11

**Issue:** System label: Chapter 2 was kept here, Bab elsewhere; unified.

**Context:**
- Before EN: Thank you for playing...
- Before ID (staged): Terima kasih sudah bermain...
- After EN: Miss Knives Original Design
- After ID (staged): Desain Asli Miss Knives

- **EN:** See you in Chapter 2!
- **Current (before):** Sampai jumpa di Chapter 2!
- **Proposed (after, staged):** Sampai jumpa di Bab 2!
- **Alternative:** — (revert to Current if you disagree)

### #14 — ch1.po#16

**Issue:** System label: True End was kept here but Akhir Sejati in prologue (Dead End is translated 19/19); unified.

**Context:**
- Before EN: Note from the devs:\nCongratulations for getting this far in the Paper Lily story!\nThank you so much for your support and enthusiasm for this little world we created. Please don't hesitate to leave a review if you have the time, it helps immensely.\n\nWe're still only two idiots making this game, so if you want to support future development please consider purchasing the supporter pack!
- Before ID (staged): Catatan dari para dev:\nSelamat sudah sejauh ini di cerita Paper Lily!\nTerima kasih banyak atas dukungan dan antusiasme kalian untuk dunia kecil yang kami buat ini. Kalau ada waktu, jangan ragu untuk meninggalkan ulasan, itu sangat membantu.\n\nKami cuma dua orang bodoh yang membuat game ini, jadi kalau kalian ingin mendukung pengembangan selanjutnya, pertimbangkan untuk membeli supporter pack!
- After EN: Change into uniform
- After ID (staged): Ganti ke seragam

- **EN:** True End 1-1 - Against All Odds
- **Current (before):** True End 1-1 - Melawan Segala Rintangan
- **Proposed (after, staged):** Akhir Sejati 1-1 - Melawan Segala Rintangan
- **Alternative:** — (revert to Current if you disagree)

### #15 — events_Ch1_Bus_B.po#21

**Issue:** Terminology: same curtains were tirai in-world but Gorden as item/objective; unified to gorden.

**Context:**
- Before EN: If I push them together, will they disappear?
- Before ID (staged): Kalau kudorong jadi satu, apa mereka akan hilang?
- After EN: Take a look behind the curtains?
- After ID (staged): Lihat ke balik gorden?

- **EN:** The bus driver must be behind these curtains.
- **Current (before):** Sopir bus pasti ada di balik tirai ini.
- **Proposed (after, staged):** Sopir bus pasti ada di balik gorden ini.
- **Alternative:** — (revert to Current if you disagree)

### #16 — events_Ch1_Bus_B.po#22

**Issue:** Terminology: same curtains were tirai in-world but Gorden as item/objective; unified to gorden.

**Context:**
- Before EN: The bus driver must be behind these curtains.
- Before ID (staged): Sopir bus pasti ada di balik gorden ini.
- After EN: Yes
- After ID (staged): Ya

- **EN:** Take a look behind the curtains?
- **Current (before):** Lihat ke balik tirai?
- **Proposed (after, staged):** Lihat ke balik gorden?
- **Alternative:** — (revert to Current if you disagree)

### #17 — events_Ch1_Bus_C.po#0

**Issue:** Terminology: same curtains were tirai in-world but Gorden as item/objective; unified to gorden.

**Context:**
- Before: — (start/end of file)
- After EN: Take a look behind the curtains?
- After ID (staged): Lihat ke balik gorden?

- **EN:** There's curtains where the driver should be.
- **Current (before):** Ada tirai di tempat sopir seharusnya berada.
- **Proposed (after, staged):** Ada gorden di tempat sopir seharusnya berada.
- **Alternative:** — (revert to Current if you disagree)

### #18 — events_Ch1_Bus_C.po#1

**Issue:** Terminology: same curtains were tirai in-world but Gorden as item/objective; unified to gorden.

**Context:**
- Before EN: There's curtains where the driver should be.
- Before ID (staged): Ada gorden di tempat sopir seharusnya berada.
- After EN: Yes
- After ID (staged): Ya

- **EN:** Take a look behind the curtains?
- **Current (before):** Lihat ke balik tirai?
- **Proposed (after, staged):** Lihat ke balik gorden?
- **Alternative:** — (revert to Current if you disagree)

### #19 — events_Ch1_Bus_C.po#5

**Issue:** Terminology: same curtains were tirai in-world but Gorden as item/objective; unified to gorden.

**Context:**
- Before EN: There's no one there, just an empty driver's seat.
- Before ID (staged): Tidak ada siapa-siapa di sana, hanya kursi sopir yang kosong.
- After EN: My seat.
- After ID (staged): Kursiku.

- **EN:** There's nobody behind the curtains.
- **Current (before):** Tidak ada siapa-siapa di balik tirai.
- **Proposed (after, staged):** Tidak ada siapa-siapa di balik gorden.
- **Alternative:** — (revert to Current if you disagree)

### #20 — events_Ch1_Ending_4_ParkingLot.po#6

**Issue:** Terminology: keypad was kept in English here, papan tombol elsewhere; unified.

**Context:**
- Before EN: A broken bus is stacked on top of it.
- Before ID (staged): Bus rusak ditumpuk di atasnya.
- After EN: It doesn't seem to be working.
- After ID (staged): Sepertinya tidak berfungsi.

- **EN:** A keypad.
- **Current (before):** Keypad.
- **Proposed (after, staged):** Papan tombol.
- **Alternative:** — (revert to Current if you disagree)

### #21 — events_Ch1_Ending_4_ParkingLot.po#11

**Issue:** Terminology: keypad was kept in English here, papan tombol elsewhere; unified.

**Context:**
- Before EN: No
- Before ID (staged): Tidak
- After EN: Looks like a mailbox.
- After ID (staged): Kelihatannya seperti kotak surat.

- **EN:** The keypad does not respond in any way.
- **Current (before):** Keypadnya tidak merespons sama sekali.
- **Proposed (after, staged):** Papan tombolnya tidak merespons sama sekali.
- **Alternative:** — (revert to Current if you disagree)

### #22 — events_Ch1_Ending_8_Lakeside_Temple.po#2

**Issue:** Terminology: shrine was kuil kecil here, kuil elsewhere; unified.

**Context:**
- Before EN: ...but you have bigger problems right now.
- Before ID (staged): ...tapi kamu punya masalah yang lebih besar sekarang.
- After EN: There's no longer a goldfish inside the bowl.
- After ID (staged): Tidak ada lagi ikan mas di dalam mangkuknya.

- **EN:** A shrine of some sorts.
- **Current (before):** Semacam kuil kecil.
- **Proposed (after, staged):** Semacam kuil.
- **Alternative:** — (revert to Current if you disagree)

### #23 — events_Ch1_Facility_B1F_ControlRoom.po#2

**Issue:** Terminology: item name is Sekering, Facility dialogue said sekring; unified to sekering (KBBI form).

**Context:**
- Before EN: Those two thingies look burnt.
- Before ID (staged): Dua benda itu kelihatan terbakar.
- After EN: Let's throw this damaged fuse away.
- After ID (staged): Ayo buang sekering rusak ini.

- **EN:** Ah, there's two blown fuses. No wonder.
- **Current (before):** Ah, ada dua sekring putus. Pantas saja.
- **Proposed (after, staged):** Ah, ada dua sekering putus. Pantas saja.
- **Alternative:** — (revert to Current if you disagree)

### #24 — events_Ch1_Facility_B1F_ControlRoom.po#3

**Issue:** Terminology: item name is Sekering, Facility dialogue said sekring; unified to sekering (KBBI form).

**Context:**
- Before EN: Ah, there's two blown fuses. No wonder.
- Before ID (staged): Ah, ada dua sekering putus. Pantas saja.
- After EN: Why? Just use it as a zero or something.
- After ID (staged): Kenapa? Pakai saja sebagai nol atau semacamnya.

- **EN:** Let's throw this damaged fuse away.
- **Current (before):** Ayo buang sekring rusak ini.
- **Proposed (after, staged):** Ayo buang sekering rusak ini.
- **Alternative:** — (revert to Current if you disagree)
