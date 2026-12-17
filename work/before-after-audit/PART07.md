# Paper Lily audit before/after — Part 7/8 (#145–#168 of 183)

Current = before the double-check audit fix. Proposed = after, already staged. Alternative for every item = revert to Current (say the #).

## 4. Calque / naturalness fixes

### #145 — events_Ch1_Global.po#833

**Issue:** Register: Nonononononono was Tidak×5 in a peer-voice panic line; sweep to Nggak — ⚠️ blind replacement only converted the first three, leaving “tidaktidak” tail. ✅ FIXED 2026-12-16: Nggak×5 in staged.

**Context:**
- Before EN: ....No...No...
- Before ID (staged): ....Tidak...Tidak...
- After EN: ...Not you again...
- After ID (staged): ...Bukan kamu lagi...

- **EN:** Nonononononono
- **Current (before):** Tidaktidaktidaktidaktidak
- **Proposed (after audit):** Nggaknggaknggaktidaktidak
- **Final (staged, side-effect fix):** Nggaknggaknggaknggaknggak
- **Alternative:** — (revert to Current if you disagree)

### #146 — events_Ch1_Global.po#961

**Issue:** Register: Nonono was Tidaktidaktidak in peer voice; unified to Nggaknggaknggak.

**Context:**
- Before EN: Maybe I'll just nap this day away.
- Before ID (staged): Mungkin aku tidur saja sepanjang hari ini.
- After EN: ...Especially after today's experience...
- After ID (staged): ...Terutama setelah pengalaman hari ini...

- **EN:** Nonono what am I saying? I have things to do.
- **Current (before):** Tidaktidaktidak apa yang kukatakan? Aku punya hal untuk dilakukan.
- **Proposed (after, staged):** Nggaknggaknggak apa yang kukatakan? Aku punya hal untuk dilakukan.
- **Alternative:** — (revert to Current if you disagree)

### #147 — events_Ch1_Global.po#973

**Issue:** Word choice: paint a symbol (ritual marking) is gambar, not lukis.

**Context:**
- Before EN: It's my first time getting intentionally spirited away.
- Before ID (staged): Ini pertama kalinya aku sengaja dibawa pergi ke dunia lain.
- After EN: Sounds simple enough.
- After ID (staged): Kedengarannya cukup sederhana.

- **EN:** Anyways... I need to tie a red thing to the phone, paint some symbol at the front door, then go to sleep.
- **Current (before):** Pokoknya... aku perlu mengikat benda merah ke telepon, melukis simbol di pintu depan, lalu tidur.
- **Proposed (after, staged):** Pokoknya... aku perlu mengikat benda merah ke telepon, menggambar simbol di pintu depan, lalu tidur.
- **Alternative:** — (revert to Current if you disagree)

### #148 — events_Ch1_Home_Exterior_Front.po#1

**Issue:** Word choice: paint a symbol (ritual marking) is gambar, not lukis.

**Context:**
- Before EN: The front door.
- Before ID (staged): Pintu depan.
- After EN: The front door. There's still no red symbol painted on it.
- After ID (staged): Pintu depan. Masih belum ada simbol merah yang dilukis di sana.

- **EN:** I need to paint a red symbol here...
- **Current (before):** Aku harus melukis simbol merah di sini...
- **Proposed (after, staged):** Aku harus menggambar simbol merah di sini...
- **Alternative:** — (revert to Current if you disagree)

### #149 — events_Ch1_MK_B1F_Hallway.po#72

**Issue:** Pronoun calque: they = the flowers, not people (mereka).

**Context:**
- Before EN: A portrait of a person with a flower pot for a head.
- Before ID (staged): Potret seseorang dengan pot bunga sebagai kepala.
- After EN: A portrait of a person with a butterfly on their face.
- After ID (staged): Potret seseorang dengan kupu-kupu di wajahnya.

- **EN:** They must smell really nice.
- **Current (before):** Mereka pasti berbau sangat harum.
- **Proposed (after, staged):** Bunganya pasti wangi banget.
- **Alternative:** — (revert to Current if you disagree)

### #150 — events_Ch1_MK_B1F_Hallway.po#77

**Issue:** Pronoun calque: singular portrait person was mereka.

**Context:**
- Before EN: A portrait of a person with blood running down their face.
- Before ID (staged): Potret seseorang dengan darah mengalir di wajahnya.
- After EN: A portrait of a person with flowers for eyes.
- After ID (staged): Potret seseorang dengan bunga sebagai mata.

- **EN:** Can they see properly?
- **Current (before):** Apa mereka bisa melihat dengan baik?
- **Proposed (after, staged):** Apa dia bisa melihat dengan baik?
- **Alternative:** — (revert to Current if you disagree)

### #151 — events_Ch1_MK_Wisteria.po#184

**Issue:** Register/naturalness: adalah overuse in the Wisteria accusation.

**Context:**
- Before EN: After the incident with that boy's leg, the authorities knocked at our door again.
- Before ID (staged): Setelah insiden dengan kaki anak laki-laki itu, pihak berwenang mengetuk pintu kami lagi.
- After EN: They talked about how I hurt that boy, how my mother healed from a fatal illness, how my eyesight came back.
- After ID (staged): Mereka bicara soal bagaimana aku menyakiti anak laki-laki itu, bagaimana ibuku sembuh dari penyakit fatal, bagaimana penglihatanku kembali.

- **EN:** "Your daughter is a witch" they said to my father.
- **Current (before):** "Putrimu adalah penyihir," kata mereka kepada ayahku.
- **Proposed (after, staged):** "Putrimu penyihir," kata mereka kepada ayahku.
- **Alternative:** — (revert to Current if you disagree)

### #152 — events_Ch1_MK_Wisteria.po#186

**Issue:** Naturalness: accused of witchcraft phrasing.

**Context:**
- Before EN: They talked about how I hurt that boy, how my mother healed from a fatal illness, how my eyesight came back.
- Before ID (staged): Mereka bicara soal bagaimana aku menyakiti anak laki-laki itu, bagaimana ibuku sembuh dari penyakit fatal, bagaimana penglihatanku kembali.
- After EN: T-That's nonsense! What are you talking about??
- After ID (staged): I-itu omong kosong! Apa yang kalian bicarakan??

- **EN:** They told us both me and my father are accused of witchcraft.
- **Current (before):** Mereka bilang kami berdua, aku dan ayahku, dituduh melakukan sihir.
- **Proposed (after, staged):** Mereka bilang kami berdua, aku dan ayahku, dituduh mempraktikkan ilmu sihir.
- **Alternative:** — (revert to Current if you disagree)

### #153 — events_Ch1_MK_Wisteria.po#192

**Issue:** Calque: share blood rendered literally; natural idiom is bukan darah dagingku.

**Context:**
- Before EN: ...
- Before ID (staged): ...
- After EN: (...Father...)
- After ID (staged): (...Ayah...)

- **EN:** I merely found her on the streets, she does not share my blood.
- **Current (before):** Aku hanya menemukannya di jalanan, dia nggak berbagi darah denganku.
- **Proposed (after, staged):** Aku hanya menemukannya di jalanan, dia bukan darah dagingku.
- **Alternative:** — (revert to Current if you disagree)

### #154 — events_Ch1_MK_Wisteria.po#209

**Issue:** Word choice: purify the village in a ritual/religious sense is menyucikan.

**Context:**
- Before EN: The adults told me my execution will be the following morning.
- Before ID (staged): Orang-orang dewasa bilang padaku eksekusiku akan dilakukan besok pagi.
- After EN: What does that even mean? Purify the village...
- After ID (staged): Apa artinya itu? Memurnikan desa...

- **EN:** They said I will be burned in order to purify the village.
- **Current (before):** Mereka bilang aku akan dibakar untuk memurnikan desa.
- **Proposed (after, staged):** Mereka bilang aku akan dibakar untuk menyucikan desa.
- **Alternative:** — (revert to Current if you disagree)

### #155 — events_Ch1_MK_Wisteria.po#246

**Issue:** Naturalness: aim correctly phrasing.

**Context:**
- Before EN: I could cut you instead.
- Before ID (staged): Aku bisa menyayatmu saja.
- After EN: Your aim is terrible.
- After ID (staged): Bidikkanmu buruk.

- **EN:** You'll never aim properly.
- **Current (before):** Kamu nggak akan pernah membidik dengan benar.
- **Proposed (after, staged):** Kamu nggak akan pernah membidik dengan tepat.
- **Alternative:** — (revert to Current if you disagree)

### #156 — events_Ch1_MK_Wisteria.po#247

**Issue:** Spelling/word choice: bidikkan→bidikan root, payah→buruk.

**Context:**
- Before EN: You'll never aim properly.
- Before ID (staged): Kamu nggak akan pernah membidik dengan tepat.
- After EN: Perhaps there are advantages to being small after all.
- After ID (staged): Mungkin ada keuntungan menjadi kecil juga.

- **EN:** Your aim is terrible.
- **Current (before):** Bidikkanmu payah.
- **Proposed (after, staged):** Bidikkanmu buruk.
- **Alternative:** — (revert to Current if you disagree)

### #157 — events_Prologue_Closet.po#27

**Issue:** Meaning: lost-and-found box is kotak barang temuan, not lost-goods box.

**Context:**
- Before EN: Some boxes filled with random objects.
- Before ID (staged): Beberapa kotak berisi benda-benda acak.
- After EN: Really?
- After ID (staged): Serius?

- **EN:** This is the lost and found box!
- **Current (before):** Ini kotak barang hilang!
- **Proposed (after, staged):** Ini kotak barang temuan!
- **Alternative:** — (revert to Current if you disagree)

### #158 — events_Prologue_Closet.po#32

**Issue:** Meaning: lose (mislay) is kehilangan, not menghilangkan (make disappear).

**Context:**
- Before EN: I lost it years ago.
- Before ID (staged): Aku menghilangkannya bertahun-tahun lalu.
- After EN: It just disappeared.
- After ID (staged): Sepatunya hilang begitu saja.

- **EN:** How do you lose one shoe?
- **Current (before):** Gimana caranya kamu menghilangkan satu sepatu?
- **Proposed (after, staged):** Gimana caranya kamu kehilangan satu sepatu?
- **Alternative:** — (revert to Current if you disagree)

### #159 — events_Prologue_Club_Occult.po#86

**Issue:** Calque: for all the wrong reasons rendered literally.

**Context:**
- Before EN: You know, you're quite the celebrity among third year students.
- Before ID (staged): Kamu tahu, kamu cukup terkenal di antara siswa kelas tiga.
- After EN: You should hang out at 3-C sometime.
- After ID (staged): Kamu harus main ke 3-C kapan-kapan.

- **EN:** ...for all the wrong reasons.
- **Current (before):** ...karena alasan yang salah semua.
- **Proposed (after, staged):** ...karena hal-hal yang nggak bagus.
- **Alternative:** — (revert to Current if you disagree)

### #160 — events_Prologue_Club_Occult.po#204

**Issue:** Calque: sick trophy = trophy of a sick mind, not a sick cup.

**Context:**
- Before EN: Ugh, you disgust me!
- Before ID (staged): Ugh, kamu menjijikkan!
- After EN: Leave me alone, please.
- After ID (staged): Tolong, biarin aku sendiri.

- **EN:** Why are you holding that like some sort of sick trophy? What is wrong with you!?
- **Current (before):** Kenapa kamu memegangnya seperti piala sakit begitu? Ada apa denganmu!?
- **Proposed (after, staged):** Kenapa kamu memegangnya seperti trofi orang sakit jiwa begitu? Ada apa denganmu!?
- **Alternative:** — (revert to Current if you disagree)

### #161 — events_Prologue_Club_Occult.po#205

**Issue:** Calque: please-placement calque; natural order is Tolong, biarin aku sendiri.

**Context:**
- Before EN: Why are you holding that like some sort of sick trophy? What is wrong with you!?
- Before ID (staged): Kenapa kamu memegangnya seperti trofi orang sakit jiwa begitu? Ada apa denganmu!?
- After EN: (It's too late to put it back...)
- After ID (staged): (Sudah terlambat untuk mengembalikannya...)

- **EN:** Leave me alone, please.
- **Current (before):** Tinggalkan aku sendiri, tolong.
- **Proposed (after, staged):** Tolong, biarin aku sendiri.
- **Alternative:** — (revert to Current if you disagree)

### #162 — events_Prologue_Club_Occult.po#219

**Issue:** Calque: enjoyed my key rendered literally.

**Context:**
- Before EN: ...of course you had it all along.
- Before ID (staged): ...tentu saja kuncinya ada padamu selama ini.
- After EN: That won't accomplish anything good.
- After ID (staged): Itu nggak akan menghasilkan apa pun yang baik.

- **EN:** Now I feel like an idiot for worrying. Hope you enjoyed my key.
- **Current (before):** Sekarang aku merasa seperti orang bodoh karena khawatir. Semoga kamu menikmati kunciku.
- **Proposed (after, staged):** Sekarang aku merasa seperti orang bodoh karena khawatir. Semoga kamu puas pakai kunciku.
- **Alternative:** — (revert to Current if you disagree)

### #163 — events_Prologue_Ending_K3.po#1

**Issue:** Calque: “Please work...” was Tolong berhasil (please succeed); natural plea is Semoga berhasil.

**Context:**
- Before EN: An X you drew with chalk.
- Before ID (staged): Tanda X yang kamu gambar dengan kapur.
- After: — (start/end of file)

- **EN:** Please work...
- **Current (before):** Tolong berhasil...
- **Proposed (after, staged):** Semoga berhasil...
- **Alternative:** — (revert to Current if you disagree)

### #164 — objectives_ch1.po#10

**Issue:** Word choice: paint a symbol (ritual marking) is gambar, not lukis.

**Context:**
- Before EN: I need to prepare the ritual before night time.
- Before ID (staged): Aku harus menyiapkan ritual sebelum malam.
- After EN: I need to paint a symbol on the front door of the house. I hope no one will see me...
- After ID (staged): Aku harus menggambar simbol di pintu depan rumah. Semoga nggak ada yang melihatku...

- **EN:** Paint symbol
- **Current (before):** Lukis simbolnya
- **Proposed (after, staged):** Gambar simbolnya
- **Alternative:** — (revert to Current if you disagree)

### #165 — objectives_ch1.po#11

**Issue:** Word choice: paint a symbol (ritual marking) is gambar, not lukis.

**Context:**
- Before EN: Paint symbol
- Before ID (staged): Gambar simbolnya
- After EN: Tie string on phone cord
- After ID (staged): Ikat tali di kabel telepon

- **EN:** I need to paint a symbol on the front door of the house. I hope no one will see me...
- **Current (before):** Aku harus melukis simbol di pintu depan rumah. Semoga nggak ada yang melihatku...
- **Proposed (after, staged):** Aku harus menggambar simbol di pintu depan rumah. Semoga nggak ada yang melihatku...
- **Alternative:** — (revert to Current if you disagree)

### #166 — objectives_ch1.po#21

**Issue:** Objective phrasing: add salt to the door → sprinkle salt in front of the door.

**Context:**
- Before EN: Untie red string
- Before ID (staged): Lepaskan tali merah
- After EN: Add salt to back door
- After ID (staged): Tambahkan garam ke pintu belakang

- **EN:** Add salt to front door
- **Current (before):** Tambahkan garam ke pintu depan
- **Proposed (after, staged):** Taburkan garam di depan pintu
- **Alternative:** — (revert to Current if you disagree)

### #167 — objectives_ch1.po#42

**Issue:** Objective phrasing: restore the sign = put the board back up.

**Context:**
- Before EN: There's a gate impeding my progress. I need to find a way to open it.
- Before ID (staged): Ada gerbang yang menghalangi jalanku. Aku harus mencari cara membukanya.
- After EN: A sign is missing from the front of the station. If I find it, I should put it back in place.
- After ID (staged): Ada papan yang hilang dari depan stasiun. Kalau kutemukan, aku harus memasangnya kembali.

- msgctxt: `objectives.name.ch1.forest_station_sign`

- **EN:** Restore the Sign
- **Current (before):** Kembalikan Papannya
- **Proposed (after, staged):** Pasang Kembali Papannya
- **Alternative:** — (revert to Current if you disagree)

### #168 — objectives_ch1.po#44

**Issue:** Objective phrasing: restore the sign = put the board back up.

**Context:**
- Before EN: A sign is missing from the front of the station. If I find it, I should put it back in place.
- Before ID (staged): Ada papan yang hilang dari depan stasiun. Kalau kutemukan, aku harus memasangnya kembali.
- After EN: I found a blue sign. I should put it back in its spot in front of the station.
- After ID (staged): Aku menemukan papan biru. Aku harus memasangnya kembali di tempatnya di depan stasiun.

- msgctxt: `objectives.name.ch1.forest_station_sign_2`

- **EN:** Restore the Sign
- **Current (before):** Kembalikan Papannya
- **Proposed (after, staged):** Pasang Kembali Papannya
- **Alternative:** — (revert to Current if you disagree)
