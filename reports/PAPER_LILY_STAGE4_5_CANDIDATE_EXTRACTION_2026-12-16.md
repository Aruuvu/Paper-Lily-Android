# Paper Lily Stage 4.5 — Candidate Extraction
Date: 2026-12-16 · Mode: BASELINE PROTECTION AND CANDIDATE EXTRACTION · No translation edits

## 1. Baseline Integrity Report
- Authoritative baseline: `~/workspace/game-porting/paper-lily/translation-full-id/staged/` (143 `.po` + `definitions/translations/id.json` = 144 files, 862,478 bytes, 8,872 entries parsed).
- Restorable backup: [paper-lily-id-baseline-2026-12-16.zip](sandbox://workspace/game-porting/paper-lily/stage4_5-baseline/paper-lily-id-baseline-2026-12-16.zip) — 330,209 bytes, SHA-256 `eadc7d64a63638eb9d76c0e2bfe0755147fa9fa3e2a46f260e80b72c670714fb`, 144 entries, testzip OK.
- Verification: every file hash inside backup matches staged baseline (144/144). Pre-existing `paper-lily-id-staged.zip` (SHA-256 `a9ad7f575fcda2a7e2f3aa75f32cc85886ca9df662887725bb3b84571631987c`, 148 zip entries incl. 4 directory entries) content-identical to backup for all 144 files, zero content diff.
- Original files not overwritten or modified.

## 2. Backup and SHA-256 Manifest
Manifest file: [SHA256_MANIFEST.txt](sandbox://workspace/game-porting/paper-lily/stage4_5-baseline/SHA256_MANIFEST.txt) (144 lines, standard sha256sum format).

<details><summary>Full manifest</summary>

```text
9935db080023b491c18d49e4efeef059851db5a4abffa31b8a458312a960053f  definitions/locale/id/ch1.po
56fb93ad936b87a8be7de0d344dd48ea014f44598cb79ed3d02cb264a96c37a6  definitions/locale/id/characters.po
1234409e3d6a768c99707e9cc70150c433bfe83ee119b612fd4026b1dd7be621  definitions/locale/id/core.po
a87e99af96dfb601b1ca5618686c9706ac5f4a211216dad86c7d694534acd6ea  definitions/locale/id/events_Ch1_Artist_1F.po
baf195275f847cc885ea800258f8bc9edb87be1d3277acdfdee7f447154efa23  definitions/locale/id/events_Ch1_Artist_2F.po
136bc00b87fc1c607534ec1cd2fc01e25665af120888e5d0ae271a0798d92bc9  definitions/locale/id/events_Ch1_Artist_3F.po
36731d6ce5f9ad5ba44ad3312d68b1e723ecb8328fc9517c5f3d854f80d05666  definitions/locale/id/events_Ch1_BlackPass_Classroom.po
b03f70beb27606e9a0a19f098e503ce1892164a85eea880d2590f647ad95586a  definitions/locale/id/events_Ch1_BlackPass_Garage.po
8c84e834a0df6c83f5f248cc279eaa23c09e07e6441fe5ec24e17893b268bc1b  definitions/locale/id/events_Ch1_BlackPass_Garage_2.po
428ef0e262e152d6c17f08877fbbaf1efe73f73657c33ca84c6c04150e6fb939  definitions/locale/id/events_Ch1_BlackPass_Hallway.po
e86033a7fbf6e282851c3853850748d589346c37f8e4eee5c9551cf4602067f7  definitions/locale/id/events_Ch1_BlackPass_Hub.po
76938f1377f947ada8fb18b9e0ae090926726d4153df94cccc6bee3fe1e6280f  definitions/locale/id/events_Ch1_BlackPass_Kitchen.po
127c5a02f9aa41faf8c85ede4c6953b9842a22aff7184048a17f751ff7bc0b2d  definitions/locale/id/events_Ch1_BlackPass_Stairs.po
d334a005631721a54fa885309e2d7c37479b380fc14a80343f32c2d62947a79b  definitions/locale/id/events_Ch1_Bus_B.po
f91c246424e17e1d8656452d0eff963f2328730237768021d9996e4af4f6b257  definitions/locale/id/events_Ch1_Bus_C.po
3f96b0e372a3076f2201b6f30c0d2ad700de72d7d1ff807d98dc3eebd3662040  definitions/locale/id/events_Ch1_Ending_12.po
b974eeda239809bcf99cf80c6fe58e1064d5300f31a24cb4f3a78000ceb791c2  definitions/locale/id/events_Ch1_Ending_4_Freezer.po
f0ab040c91974c3fb82d2b6b6110c8bf6688827e831e802c7a143da3089fd5f9  definitions/locale/id/events_Ch1_Ending_4_ParkingLot.po
8cb1338bdc2cca6fc00ecc8795a21cf0eb356e04a404fe468db87918069527d6  definitions/locale/id/events_Ch1_Ending_8_Lakeside.po
4836bee133061d3020d023c67d714d04701ae77c50e668bc946f4f042647519b  definitions/locale/id/events_Ch1_Ending_8_Lakeside_2.po
a92054707ea49f074a3a6364f93a1385a8f3add2095754c14e0c559736ab529b  definitions/locale/id/events_Ch1_Ending_8_Lakeside_Temple.po
bfd1ab2160c69ab8416777550ae4fb04928a3d07337df3f57ae6a3122892c948  definitions/locale/id/events_Ch1_Facility_B1F_ControlRoom.po
c0c20e1f1ddb73d1c7a88c73c2d8db603afafeac94d45c680057e0a4f7e6fc20  definitions/locale/id/events_Ch1_Facility_B1F_Elevator.po
424a014777aa3d9f436315f54f8390419e1967661f2f2cc2e96bb0674b67a896  definitions/locale/id/events_Ch1_Facility_B1F_Hallway.po
a98ede4ede9f1105b91f5238942af95ffbe0239c5079a1fbfbba779c4e4e1d6c  definitions/locale/id/events_Ch1_Facility_B1F_PrivateRoom_A.po
d28a0e1ec345e2b9fb9c5a9a71f4b40dfcda83a57772503a30f8704aac4e9e34  definitions/locale/id/events_Ch1_Facility_B1F_PrivateRoom_C.po
b057265aa9cf74021498b89c218b60b341e5c7cb181f040e9fd8568b4f4bc77a  definitions/locale/id/events_Ch1_Facility_B2F_Archives.po
e869462f5799388c4fb7a8e1849ad163c1ca8007808d0f9e07a7221b4b7dcaaf  definitions/locale/id/events_Ch1_Facility_B2F_Bathroom.po
7057d8cbccd4a730ae8c9c752ce294d5476cd47340f435df2525266d1011c811  definitions/locale/id/events_Ch1_Facility_B2F_ChartRoom.po
d490659f6a95770cbf290c3b5ad4db6388b4349d0c26a498df10f4da5794c420  definitions/locale/id/events_Ch1_Facility_B2F_CouncilRoom.po
91c6bb8be5cabc3ecc803e0417ce5dab44dab12864bc2bcabca9adedf4ec4ed7  definitions/locale/id/events_Ch1_Facility_B2F_Dungeon_1.po
cb9eb312a6a617e06e8f224398f47990f83ca6e58e52cc05ce6efb346ad48488  definitions/locale/id/events_Ch1_Facility_B2F_Dungeon_2.po
d695d3e04830590ce901ef2d407388c2e7dc17f811e32f9e213da20e69b1546b  definitions/locale/id/events_Ch1_Facility_B2F_Hallway_East.po
7bdecadf55e5207d67d9d5799d15dea49ed4bad512bbdbaed48f8ef03f9b0f50  definitions/locale/id/events_Ch1_Facility_B2F_Hallway_West.po
0f37660fd00545c06900b0d60150ab57ed117765937aa16c49e0eb347348a41a  definitions/locale/id/events_Ch1_Facility_B2F_Lab.po
0c58adcea8c39ca64da9ccdf9b8b9754dcede351fb7a354e31ffadd805f51919  definitions/locale/id/events_Ch1_Facility_B3F_East.po
064b3143a6982aa7053817df7fe570d518c04aed931d368d5296510369dd58e2  definitions/locale/id/events_Ch1_Facility_B3F_Exit.po
5dbb6589bb6b80ecf5274efd3d4e8c54f0599e70a06fc26b9b966037514a22fb  definitions/locale/id/events_Ch1_Facility_B3F_Hallway.po
08ee0ce6b63d9d2a55068ed3964c9f32b565e90ff56133ef6b811234f0e00374  definitions/locale/id/events_Ch1_Facility_B3F_MK.po
efb46952c89bda58ada80823cb4750b8e0fe409a1a0137ce8606afb54e088519  definitions/locale/id/events_Ch1_Facility_Elevator.po
fcbecd852d99580685517de4607c88ecdb1ce27f47be900713b9046233808344  definitions/locale/id/events_Ch1_Facility_Main_Hall.po
5612817b3743f51d5cafa61d71e811f8912ff20c0a2c177ee73e381d7d5bc040  definitions/locale/id/events_Ch1_FairyRing_B1F_Bus.po
8dbc11c67aea85d9563f9146b1ff56c2a5536d30a7563cd513a021ced4b7c8e1  definitions/locale/id/events_Ch1_FairyRing_B1F_Entrance.po
86ab995720874862d97bf8e895d697723564caa2648490357d29f98fd390c589  definitions/locale/id/events_Ch1_FairyRing_B1F_Hallway.po
403fd30e69c2a13a2c7fefede9b4ee1b2d1f59a5d4d470ba9dfca75029adaba1  definitions/locale/id/events_Ch1_FairyRing_B2F_Hall_1.po
3ed8fc6dee064d756a96fba449c81c2c2322e44e54ee3083a1fc8afdc8c3f320  definitions/locale/id/events_Ch1_FairyRing_B2F_Hall_3.po
d4c31251cc0136e8c053e336ea3aa6195a2bfe5fc3fc36d651aa4868c1cbb812  definitions/locale/id/events_Ch1_FairyRing_B2F_Puzzle_1.po
56a7ed28575e95ef144dd6469595017fed42f07b83b722dbac420427005c0fe1  definitions/locale/id/events_Ch1_FairyRing_B2F_Puzzle_2.po
f618253b99cd4686c9b8b7e240532f90a747fb1e9ed7e19ec09eb54ca7d2b693  definitions/locale/id/events_Ch1_FairyRing_B3F_Bath.po
435fdc28e905ff86247733ff948aa0df63bbe2fa82e9b879ed55635021e9c0b3  definitions/locale/id/events_Ch1_Forest_Artist.po
f7e20ee2c501b20700642b5c9a47e9d5da4c3e3a95772ce3760e2d3e330022d5  definitions/locale/id/events_Ch1_Forest_Bus_Stop.po
a8bb90c11d9d3c1b67bd8ecbc81698deec8417ee642aebbfa917acb8fbbcac5c  definitions/locale/id/events_Ch1_Forest_Center.po
3f27c7fcd2ed48a5c16c649b9808e0a988c9e6c0dc57f3fde266f7cfa9a8f85b  definitions/locale/id/events_Ch1_Forest_Center_North.po
eeaef58d7af2b0daf1f13c3219915f25d32c7e9ae255914a8c6da5e18c2b579e  definitions/locale/id/events_Ch1_Forest_Entrance.po
330417a2cc97023766cf671c010f2cd0c3822988a514df9796ce068966bc582f  definitions/locale/id/events_Ch1_Forest_Grave.po
994f7360952bf30b3faf3e73f9678a34449783605491bf4f118a70f8d31c014d  definitions/locale/id/events_Ch1_Forest_Lakeside.po
111a54e08eb15cbe713c33e14e6b26fa090487440eecd8b65dd037d1c329e15b  definitions/locale/id/events_Ch1_Forest_Lakeside_2.po
0d13ec5b4b60722b87d7ca08e9b1770b62c5c9df2522d970ecaaf7da37635f1c  definitions/locale/id/events_Ch1_Forest_Lakeside_3.po
331d323177268443c19b6e64483b3db185a22cdd7860b71501f4c8f85b4f8a7e  definitions/locale/id/events_Ch1_Forest_Lakeside_North.po
842c843acfbf373e822ed633d03aed95c7e308ce0656627eeb1c288d3dee0983  definitions/locale/id/events_Ch1_Forest_Lakeside_Temple.po
2f01a2ee12036644489c2f31da952f3bab37703eb32120515e2b343da5cb4fa0  definitions/locale/id/events_Ch1_Forest_Lakeside_Tent_Exterior.po
ac597b7259ccbdfa3b4e714fb5554bbaded8d697af4343936009fabe45008858  definitions/locale/id/events_Ch1_Forest_Lakeside_Tent_Interior.po
41c1cb2c4e6f60005478a9a66d88aad3502c4158c5af014c7adc76a3a00febeb  definitions/locale/id/events_Ch1_Forest_Lakeside_Vista.po
9a85c063cc02070ce44dd8138007a639589a3a2a9893272c1788bb70b01b39f9  definitions/locale/id/events_Ch1_Forest_LockedSite.po
709a7bb9bfa93c8636483b6b42427ed6d781ea6f6c1284e00867b5235a199e4f  definitions/locale/id/events_Ch1_Forest_LockedSite_Entrance.po
8479aaea9d12d3871c393d1bf036b45cb259216025519ebcc1296ecc70485755  definitions/locale/id/events_Ch1_Forest_Path_1.po
6ddf5d7c2998aa54af7c84990d1a9c111dd6b75fce2365283b19819a86fe96f9  definitions/locale/id/events_Ch1_Forest_Path_2.po
778e79a79d1a822b9b4879aa18257cb0f9b0d9d92ef3123039d00be4271c8e94  definitions/locale/id/events_Ch1_Forest_Path_3.po
efdb997a0b467cf1ac71164622ab694985f60f45ad028a6dd42bb68c04d5f77f  definitions/locale/id/events_Ch1_Forest_Path_4.po
aadb11046e2785f81379844151ebfc403bd66128958dc9fe74455f3940905c09  definitions/locale/id/events_Ch1_Forest_Red.po
f54bd91cc05653b9862d149f88576cafce19684402f527962db6d3f5f845cdb6  definitions/locale/id/events_Ch1_Forest_Secret_1.po
1963d6faa74800f62f6d13eea6c02ba93f2c7fbccee9af12f3737807e63daeb2  definitions/locale/id/events_Ch1_Forest_Secret_2.po
f5b66edb966b482959728646521ed76b3124d256dbc9308730bf2d203ae6a8eb  definitions/locale/id/events_Ch1_Forest_Station_Interior_Hallway.po
91ebcac16389f5a374bacb05951a92da23405777eedc56db03164f89ab6f9240  definitions/locale/id/events_Ch1_Forest_Station_Interior_Main.po
28d54d11cf294b277457e856eb8b69b07cf7f1a12d3d4f790e9c74d482bbeb4f  definitions/locale/id/events_Ch1_Forest_Station_Path.po
aa758d17857e5116af462b50c743d31df7060d298415e6792215876be55ff06b  definitions/locale/id/events_Ch1_Forest_Station_Platform.po
b6ef11a98e226d6fadf95b8682e4f0650d07470e360ef72b57376b5c9a550f93  definitions/locale/id/events_Ch1_Forest_Station_Platform_On_Tracks.po
0fe910ccb4ba1c9e231ff34439bd633fbdbec32f79d86443580ff7af1506300e  definitions/locale/id/events_Ch1_Forest_Station_Tracks.po
52d834d017eb978c0d76ffe28a0617084aba24f60897ac55ccf6d24d3ea78a35  definitions/locale/id/events_Ch1_Forest_Station_Tracks_2.po
608771d725481688c83344c92fef4a2a9d3d765e775f2caa4285d9c532580d38  definitions/locale/id/events_Ch1_Garden_ExitRitual.po
361c30b6e16f13b1a79b55ad2afad26f055d687eb0e4e8abdfb9773c5e982572  definitions/locale/id/events_Ch1_Global.po
5027fd9d923ece240783c2e198a1458f1237dbde06ce6e3f260fb471d5426124  definitions/locale/id/events_Ch1_Home_1F_Bathroom.po
c27b9f85521d0db09cb9799202e9da2e17685508be26b250fb967e5bf3b4903c  definitions/locale/id/events_Ch1_Home_1F_Garage.po
9fa6283936b0b968f2f8638e901612f514f55e0f152d78a70cd6ab48d8ef01f0  definitions/locale/id/events_Ch1_Home_1F_Kitchen.po
c34275d019cd74013230df3c18ba3302ac8c31b11d4657000c8d7ae95586ce93  definitions/locale/id/events_Ch1_Home_1F_Livingroom.po
ec657f6e6c16e40687cbe270662185554e4a0b0dc7c160399c59230a139dee98  definitions/locale/id/events_Ch1_Home_2F_Bathroom.po
bb781fe2994355c78d3dbce18c8c6f3f11d80fb70968ba9e83b55d8b81863156  definitions/locale/id/events_Ch1_Home_2F_Bedroom_A.po
15258cda11432d77dfcedaaecd4f752628460a27e8ca2829948420ec2a6250e0  definitions/locale/id/events_Ch1_Home_2F_Bedroom_C.po
84a0cd7e7cb43322f68946149b19092ea01f2819f9ac464c1d3ab7754c5f47e7  definitions/locale/id/events_Ch1_Home_2F_Hallway.po
35e00aed732b57e8dc397d315fd14a9ce6f3756ee49fb6937d61587f8feb231b  definitions/locale/id/events_Ch1_Home_Exterior_Back.po
eb6a20316ac4d619e7ff97dac7c6551864de04b7203d5cddbdf2b4467cf8a35a  definitions/locale/id/events_Ch1_Home_Exterior_Front.po
1b713c9853a45bf3abfa3294861a05d4a616e5f7fc943edb737d0346fa7660c5  definitions/locale/id/events_Ch1_Library_Doorknob.po
56183f7cb485ee95be062f74362bd8b826857f69cdcced19c48675d1853c6d33  definitions/locale/id/events_Ch1_MK_B1F_Cages.po
a93e398345b4355cb8657c0dc17db5213093dbb092b511c81eda1393c1e43b39  definitions/locale/id/events_Ch1_MK_B1F_Hallway.po
eb127ebf3396ff9de1e4957bd4ac2af3dcd5f0cf557c41d6fc4047d58d4435ca  definitions/locale/id/events_Ch1_MK_B1F_Paintings.po
505814806e7189d1d6a71e9510cfd86a4837a53eb37d2f3fc3d8a366de448e6d  definitions/locale/id/events_Ch1_MK_B2F_Cages.po
14a5d3fd1fb6e2a403d71a2b41456c6e18362911dbb4fdbcbf9d05a4ccc07a5c  definitions/locale/id/events_Ch1_MK_B2F_Hallway.po
3f57bd40d44ec65e3220eb5a83f6704e07d4b6f02539b8ac5368e34901d2d688  definitions/locale/id/events_Ch1_MK_Bathroom.po
8b3d0223f6f4ea5b6b1aae3605610ff1edaec9f68399738f5fe2252ca339d36a  definitions/locale/id/events_Ch1_MK_Bedroom.po
b4a2de3ec644e4f19dbb757069d72339200210b3bf378f98ab7b2cb507ec4e3f  definitions/locale/id/events_Ch1_MK_Chase_Painting.po
2b31c5d9704330beed31eca04ebf27ddc7163fb12efd1aa35324b10359cd62a7  definitions/locale/id/events_Ch1_MK_Kitchen.po
45b7b13e6ac776533cf28487342684b9bc8c659f034896d34e096dd7044f26c1  definitions/locale/id/events_Ch1_MK_Library.po
4da482a9273b58ef4c18abb94ec1d8a9ea54bbe1ff1883d746fbddbb6e587136  definitions/locale/id/events_Ch1_MK_Livingroom.po
4a5e2dbcc21cb5419f69cb4513ce6f5fa25294a5bb703c744a8e239aad4c9860  definitions/locale/id/events_Ch1_MK_Stairway.po
e8be8b7847d5aee3e4cd3f53b71bf45a0d13558002193319d7b679a9e041ec85  definitions/locale/id/events_Ch1_MK_StressRoom.po
738b0d9810af7a4aeaf52d9b9439738abf898ee917f71534a1d867fc7405a2c6  definitions/locale/id/events_Ch1_MK_Wisteria.po
9a0059cd52a214a4c1cc91ae3c7fa2e0027705e949d39e2bee0993fc63c04f97  definitions/locale/id/events_Ch1_Red_1F.po
fc68bc71b8574a6b7697e2580c795f5fa3d26d33905c3879e17d4c130a35b280  definitions/locale/id/events_Ch1_Red_B1F.po
84d4f70694cd4e1596bb1aad73be7e5561d944da603397ddd4a7dc5349b04114  definitions/locale/id/events_Ch1_Red_Path.po
d87fcecbb24f779c8476c1bb4e0b200cd006baec20c367450cb8ce612cec9de2  definitions/locale/id/events_Ch1_Shop_Back.po
d40b7f68b65dcc95d9c9b0a6660901416e31c630f26b404bd0163c48ea877552  definitions/locale/id/events_Prologue_Classroom_1.po
0078bd89c426f7377c56fcfc4341ae54bfa97ece87747f0e8a9bcf6707ca794c  definitions/locale/id/events_Prologue_Classroom_2.po
e27640ce1030d359798d6a1e89a15d6c4a5324bac171e5f28f9de909dbc50f08  definitions/locale/id/events_Prologue_Classroom_3.po
bb12734077c2e1f702f61a3a8d2c178745a3d3f12105e6acb758f356e986375a  definitions/locale/id/events_Prologue_Closet.po
4e0c936211ea4450b3320dda05e64aa9a0902064af5cb23569fb9fbc5f3758f0  definitions/locale/id/events_Prologue_Club_Occult.po
6e6a608ea0d69a5c11e2ed6609d9ba7c2a8db00e75b48c8f71a97068d85d1df6  definitions/locale/id/events_Prologue_Club_Theater.po
8fcac78159f5156c2b08503f2b69732b73e8d60a0dcd1323dceac2f33e27b4d4  definitions/locale/id/events_Prologue_Ending_K3.po
203f24814605eb95001575dbf22b74dcbc7c14e568e245b5f41f6d65300dab79  definitions/locale/id/events_Prologue_Ending_K5.po
26adbe3566b7b4b6edb2a2b6ac0e23bab8b0ce9bf2f33f9cd238884c6ea489ce  definitions/locale/id/events_Prologue_Ending_K7_1.po
c0623929753d763c20cf3b2b0ea5571fd1c166ec7656bb1f77d85cef56b741e1  definitions/locale/id/events_Prologue_Ending_K7_2.po
caa60d0a1b47b0d9c6d8cf41015bd61dedce6534f8782c777799797ef04250e8  definitions/locale/id/events_Prologue_Ending_K7_3.po
ddfad4e96f16111d2e0ded6a5861c27a27f8718d56fb9208974e36992fec9272  definitions/locale/id/events_Prologue_Garden.po
09b59a27ff73a72421d7bf78f7c90afe20cf4446ec30b6742f5635b9c8d244b6  definitions/locale/id/events_Prologue_Global.po
fa9175ad3c0f0b6ef1a6d04da7a27870391c57c54e89becac5f59e1544fb9df3  definitions/locale/id/events_Prologue_HOD.po
cff3fe2bc569cfd5a07235264074326aa0bbcf3cae28f3995a7c7740a52afcfc  definitions/locale/id/events_Prologue_HOD_Death.po
f4afc070e2344b16f5a16ced75f69374bc5b97cb2f2f851caea48721cd0127a5  definitions/locale/id/events_Prologue_Hallway.po
c1401504cd07971a51232ed1ec1f9b5cb880ec04f2705d4a65e312ff3867b386  definitions/locale/id/events_Prologue_Hallway_2.po
55234af30a28bce7c1d63b3bed69e31b58af9f07626b314901e27bb0d086111f  definitions/locale/id/events_Prologue_Nightmare_1.po
895645b08f4f616c0e2b4abeaeb54fee5cbd0a3990db4781eb8c92a27a508ebe  definitions/locale/id/events_Prologue_Nightmare_2.po
7936750a76bc9ba715a1abbdf7fae4cebbfacb42f163f7c9ce7a93e31b644396  definitions/locale/id/events_Prologue_Nightmare_3.po
8bda7a724fcf6cffe7e322ba5645351d6591f3aa43fae769ad4c216ab9843139  definitions/locale/id/events_Prologue_Nightmare_4.po
6ab9bccca78f77d72b9cc8a7ecc4c05e7905025237dfb1fbd9581a5da16336b5  definitions/locale/id/events_Prologue_Nightmare_5.po
9e46d01466588c04804ce9dd2c1100e78b2f95b4deffbaf0ab92a8857faecf98  definitions/locale/id/events_Prologue_Nightmare_6.po
2c48bb33aab025c2155d32bc7aa513392d416c659a618ac39e6f123a113f6675  definitions/locale/id/events_Prologue_Nightmare_7.po
0c74f7d6973089f2d1fff16b98b37cb82c7246a8ea34a2490ac4676e68a9def7  definitions/locale/id/events_Prologue_Nightmare_8.po
7dfe8698b7c6bde4bc641e93e60d13681ed01250786613f883ff9cbeb17a4567  definitions/locale/id/events_Prologue_Nightmare_Office.po
02aa49f273f0623bbe1a05609b0e920f7a349219599db73637f78ca100e7db60  definitions/locale/id/items_ch1.po
412bce4e6bce96fa4809cb8cf1c2fc83223fa6f646225e8c509d56a44ef75dcb  definitions/locale/id/items_prologue.po
d9360ddd22313dc9d5dab963b23355d6c0ce985d78a3d665fced1fba46cb258e  definitions/locale/id/objectives_ch1.po
0e826215c1adcdc5a2a652bc40d14c33c460b8b4be06d9c25ab047097b720666  definitions/locale/id/objectives_prologue.po
e05238ccc441720f22d644673c226d36c3344e5fb73d38c2917fef08df47a0eb  definitions/locale/id/prologue.po
d85426e001dc0b3cd1928bc7935341fcb4501f545ff50584c78711d893e88c1a  definitions/locale/id/save.po
8c0a9a3bcb410b4d36499f65225b1826a3fc40d5f098d0192f943f3628154032  definitions/locale/id/tutorials.po
ae5883540d4f9eeda8cf324b5dac68176f65e868aa1d2fcb49b9d9a4259bfc80  definitions/translations/id.json
```
</details>

## 3. Candidate Extraction Methodology
- Verified candidates: Stage 1/2 samples scoring <8.0 (30 lines), priority by score/severity per Stage 4.4: P0 <6.0 meaning/broken, P1 6.0–6.9 significant, P2 7.0–7.9 awkward/minor.
- Suspected candidates: corpus pattern extraction over all 8,872 parsed entries — EN profanity markers (66 hits) with no ID profanity/mild marker, formal-drift twins, temporal twins — manually bounded to 15 evidence-linked lines. Pattern hit ≠ proven error; owner review decides.
- Context = neighbouring entries in same file (±1, EN shown). Speaker from `msgctxt .dlg.<name>` = CONFIRMED; no msgctxt = UNCERTAIN, never invented. Profanity candidates follow Stage 4.3 E/P separation and attribution gating; Paper Lily mappings stay project-isolated.
- Not a whole-corpus quality audit: 45 candidates from 70 audited samples + bounded patterns.

## 4. P0 Candidate Register
| ID | EN | Current ID | Location | Context (±1) | Speaker/confidence | Category | Priority justification | Evidence | Strategy |
|---|---|---|---|---|---|---|---|---|---|
| PL45-V001 (Verified) | You shut the hell up. You're dead meat, jerk. | Kamu diam saja. Kamu sudah jadi tamat kamu, bajingan. | `events_Ch1_Forest_Lakeside_Tent_Interior.po:68` | ... ⏐ Farewell, little brother. It has been a displeasure. | ch1_terrarium (msgctxt, CONFIRMED) | A Idiom/C Profanity | P0 — meaning/broken | Stage1#11 score 4.5 | Function-first reconstruction, owner per-line approval |
| PL45-V002 (Verified) | You really should make an effort to be more lively. | Kamu benar-benar harus berusaha lebih hidup. | `events_Prologue_Nightmare_Office.po:93` | ... ⏐ You only have until I decide I'm done playing around with you, you know? | kat (msgctxt, CONFIRMED) | D Semantic/ambiguity | P0 — meaning/broken | Stage2#38 score 5.7 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V003 (Verified) | Yeah, well, I wasn't going to do this ritual without a plan. | Iya, yah, aku tidak akan melakukan ritual ini tanpa rencana. | `events_Ch1_Home_Exterior_Back.po:58` | Really?! ⏐ Thank goodness. | unknown (no msgctxt, UNCERTAIN) | D Temporal | P0 — meaning/broken | Stage2#36 score 5.9 | Native Speaker Test / temporal-anchor check, owner approval |

## 5. P1 Candidate Register
| ID | EN | Current ID | Location | Context (±1) | Speaker/confidence | Category | Priority justification | Evidence | Strategy |
|---|---|---|---|---|---|---|---|---|---|
| PL45-V004 (Verified) | (Joke's on you... I don't make friends.) | (Sayang sekali buatmu... aku tidak mencari teman.) | `events_Ch1_MK_B2F_Cages.po:95` | ... ⏐ That's not gonna cut through this cage. | lacie (msgctxt, CONFIRMED) | A Idiom/F Humor | P1 — significant idiom/emotion/voice | Stage1#14 score 6.0 | Function-first reconstruction, owner per-line approval |
| PL45-V005 (Verified) | Red's being a little bitch about it. | Red bersikap menyebalkan soal itu. | `events_Ch1_Red_B1F.po:473` | Why do you think I'm locked up? ⏐ ... | unknown (msgctxt, CONFIRMED) | C Profanity | P1 — significant idiom/emotion/voice | Stage2#5 score 6.3 | E/P contextual calibration, attribution-gated |
| PL45-V006 (Verified) | Well, I personally think you could go back and apologize. | Yah, menurutku pribadi kamu bisa kembali dan minta maaf. | `events_Ch1_Facility_B2F_Bathroom.po:199` | Well, I personally think you should have a bit of faith in him! But it's up to you. ⏐ Nothing wrong with making a friend, right? Still, it's up to you. | hiro (msgctxt, CONFIRMED) | B Naturalness | P1 — significant idiom/emotion/voice | Stage2#37 score 6.4 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V007 (Verified) | Until you reach a point where doing nothing does more damage than doing anything. | Sampai kamu mencapai titik di mana nggak melakukan apa-apa lebih merusak daripada melakukan apa pun. | `events_Ch1_Global.po:3517` | Change is uncomfortable. It's always easier to leave things the way they are. To let the flow carry  ⏐ When this happens, change is no longer a choice. It's a consequence. | non-dialogue/system (events.Global.ch1_forums.choice.Check out the forums?, CONFIRMED non-speaker) | B Naturalness | P1 — significant idiom/emotion/voice | Stage2#40 score 6.4 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V008 (Verified) | Give me a break man, it's not like those things are just lying around. | Beri aku kelonggaran, kawan, benda-benda itu nggak tergeletak begitu saja di mana-mana. | `events_Ch1_Facility_Main_Hall.po:325` | Oh. ⏐ (I guess that's true...) | lacie (msgctxt, CONFIRMED) | A Idiom/B | P1 — significant idiom/emotion/voice | Stage1#17 score 6.5 | Function-first reconstruction, owner per-line approval |
| PL45-V009 (Verified) | Piss off, Kat. And give me that! | Pergi sana, Kat. Dan berikan itu padaku! | `events_Prologue_Club_Occult.po:780` | ...Yes? ⏐ You don't even care? Whatever. Give me that! | kat (msgctxt, CONFIRMED) | C Profanity | P1 — significant idiom/emotion/voice | Stage2#7 score 6.6 | E/P contextual calibration, attribution-gated |
| PL45-V010 (Verified) | Do you have a screw loose? | Apa ada sekrup yang lepas di kepalamu? | `events_Ch1_Facility_Main_Hall.po:612` | ... ⏐ Look, I know it sounds crazy! | lacie (msgctxt, CONFIRMED) | A Idiom | P1 — significant idiom/emotion/voice | Stage2#1 score 6.8 | Function-first reconstruction, owner per-line approval |
| PL45-V011 (Verified) | ...Damn. That was pretty metal. | ...Sial. Itu tadi cukup metal. | `events_Ch1_Forest_Lakeside_Tent_Interior.po:113` | What's taking so long?! ⏐ It stinks though. | non-dialogue/system (events.Ch1_Forest_Lakeside_Tent_Interior.item_caterpillar.ch, CONFIRMED non-speaker) | A Slang | P1 — significant idiom/emotion/voice | Stage2#3 score 6.8 | Function-first reconstruction, owner per-line approval |
| PL45-V012 (Verified) | How... Why can't you just go away... | Bagaimana... Kenapa kamu nggak bisa pergi saja... | `events_Ch1_Global.po:2609` | GET OUT. ⏐ Every time I try to be at peace... | lacie (msgctxt, CONFIRMED) | B/E Emotion | P1 — significant idiom/emotion/voice | Stage1#2 score 6.8 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V013 (Verified) | Kat, if you keep doing what you're doing, things won't end well. | Kat, kalau kamu terus melakukan apa yang kamu lakukan, hasilnya tidak akan baik. | `events_Prologue_Ending_K7_3.po:47` | Excuse me...? ⏐ Do you know this person, Kat? | kat (msgctxt, CONFIRMED) | B Naturalness | P1 — significant idiom/emotion/voice | Stage2#31 score 6.8 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V014 (Verified) | So I'm not that hungry, but... maybe I should make sure to keep my energy up. | Jadi aku nggak terlalu lapar, tapi... mungkin aku harus memastikan energiku tetap terjaga. | `events_Ch1_Global.po:600` | And mom's leftovers were kind of stale... ⏐ Okay. | lacie (msgctxt, CONFIRMED) | B Naturalness | P1 — significant idiom/emotion/voice | Stage2#33 score 6.8 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V015 (Verified) | So, what's got you doing deadly rituals? | Jadi, apa yang membuatmu melakukan ritual mematikan? | `events_Ch1_Global.po:2283` | You're fine. ⏐ Huh? | sai (msgctxt, CONFIRMED) | B Naturalness | P1 — significant idiom/emotion/voice | Stage2#32 score 6.9 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-S015 (Suspected) | But I wasn't going to get anywhere unless I moved. | Tapi aku nggak akan sampai ke mana-mana kalau nggak bergerak. | `events_Ch1_Global.po:391` | But the sensory deprivation... is really starting to get to me. ⏐ I decided to stop walking for a while. | lacie (msgctxt, CONFIRMED) | D Temporal | P1 — significant idiom/emotion/voice | Pattern twin: wasn't going to | Native Speaker Test / temporal-anchor check, owner approval |

## 6. P2 Candidate Register
| ID | EN | Current ID | Location | Context (±1) | Speaker/confidence | Category | Priority justification | Evidence | Strategy |
|---|---|---|---|---|---|---|---|---|---|
| PL45-V016 (Verified) | Come on Ponytail, don't chicken out on me now. | Ayolah Kuncir, jangan pengecut sekarang. | `events_Prologue_Closet.po:210` | It's... so dark. ⏐ Don't call me that. | non-dialogue/system (events.Prologue_Closet.misc_shelf3.choice.Take it?, CONFIRMED non-speaker) | A Idiom/E | P2 — awkward/minor drift | Stage1#18 score 7.0 | Function-first reconstruction, owner per-line approval |
| PL45-V017 (Verified) | What the-! | Apa—! | `events_Prologue_Club_Occult.po:967` | No ⏐ I'm so sorry! Oh dear me, let me pick that up for you! | non-dialogue/system (events.Prologue_Club_Occult.misc_bag.choice.Push the bag?, CONFIRMED non-speaker) | C Profanity/E | P2 — awkward/minor drift | Stage1#24 score 7.0 | E/P contextual calibration, attribution-gated |
| PL45-V018 (Verified) | I feel like I'm hearing things... | Aku merasa seperti mendengar sesuatu... | `events_Ch1_Global.po:338` | ...!? ⏐ ...! H-Hiro...?! | lacie (msgctxt, CONFIRMED) | D Semantic/F | P2 — awkward/minor drift | Stage2#25 score 7.08 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V019 (Verified) | No shit, it doesn't bode at all! | Ya jelas pertanda buruk! | `events_Ch1_Global.po:133` | This doesn't bode well. ⏐ It's fine, elevators always have an emergency exit. | sai (msgctxt, CONFIRMED) | C/F Humor | P2 — awkward/minor drift | Stage2#2 score 7.2 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V020 (Verified) | Ah. I spot a shiny over there. | Ah. Aku melihat sesuatu yang berkilau di sana. | `events_Ch1_Facility_B2F_Archives.po:122` | Hmm... ⏐ A... "shiny"? | non-dialogue/system (events.Ch1_Facility_B2F_Archives.move_vent.choice.Crawl insi, CONFIRMED non-speaker) | A Slang | P2 — awkward/minor drift | Stage2#14 score 7.3 | Function-first reconstruction, owner per-line approval |
| PL45-V021 (Verified) | There's a certain level of desperation needed for someone to dig through the trash. You're not at that level. | Ada tingkat keputusasaan tertentu yang dibutuhkan seseorang untuk mengobrak-abrik sampah. Kamu belum sampai tingkat itu. | `events_Prologue_Club_Occult.po:1227` | A trash can. It seems to be full. ⏐ A cool breeze blows in from outside. | non-dialogue/system (events.Prologue_Club_Occult.misc_radio.choice.Turn it on?, CONFIRMED non-speaker) | B/E Register | P2 — awkward/minor drift | Stage2#17 score 7.3 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V022 (Verified) | [color=green]Tomas_B, 11 months ago[/color]\n[u][color=teal]@helpfulM0D[/color][/u] ok sorry if my question was out of place. im happy to have this site even if its funded by Big Doorknob haha >_> | [color=green]Tomas_B, 11 bulan lalu[/color]\n[u][color=teal]@helpfulM0D[/color][/u] oke maaf kalau pertanyaanku nggak pada tempatnya. aku senang punya situs ini meskipun didanai Gagang Pintu Besar haha >_> | `events_Ch1_Global.po:3469` | [color=green]Shaaaaawn, 11 months ago[/color] / Fair bro you make a good point... I think i'll buy a ⏐ That's where I ordered my ${item:ch1.doorknob_return}. | non-dialogue/system (events.Global.ch1_forums.choice.Check out the forums?, CONFIRMED non-speaker) | D Semantic | P2 — awkward/minor drift | Stage1#7 score 7.4 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V023 (Verified) | I would definitely steal one of these if they weren't so darn heavy. | Aku pasti akan mencuri salah satunya kalau nggak seberat itu. | `events_Prologue_Classroom_3.po:63` | Some world encyclopedias. ⏐ You can borrow my books if you need... | narrator (msgctxt, CONFIRMED) | C Profanity | P2 — awkward/minor drift | Stage2#20 score 7.4 | E/P contextual calibration, attribution-gated |
| PL45-V024 (Verified) | [color=green]xXOccultfanXx, 7 months ago[/color]\n[u][color=teal]@Kasaju_86[/color][/u] just bc you've been on this website for longer, doesn't mean you gotta be an entitled a**. Some of us are just trying to have fun here. | [color=green]xXOccultfanXx, 7 bulan lalu[/color]\n[u][color=teal]@Kasaju_86[/color][/u] cuma karena kamu di situs ini lebih lama, bukan berarti kamu harus jadi b*jingan yang merasa berhak. Sebagian dari kami cuma mau bersenang-senang di sini. | `events_Ch1_Global.po:3397` | Please stop spreading misinformation, you're risking people's lives. Also it's "you're", are you fiv ⏐ [color=green]Kasaju_86, 7 months ago[/color] / You're right. I don't know why I bothered. Have fun w | non-dialogue/system (events.Global.ch1_forums.choice.Check out the forums?, CONFIRMED non-speaker) | C/E Register | P2 — awkward/minor drift | Stage1#22 score 7.5 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V025 (Verified) | (It's just two girls. You can put up with it.) | (Cuma dua gadis. Kamu bisa menahannya.) | `events_Ch1_Global.po:3804` | (Lacie... relax.) ⏐ That girl.. isn't she the daughter of the family who lives on the next block? | lacie (msgctxt, CONFIRMED) | A Idiom | P2 — awkward/minor drift | Stage1#28 score 7.5 | Function-first reconstruction, owner per-line approval |
| PL45-V026 (Verified) | What. The. FUCK. | Apa. Apaan. SIALAN. | `events_Ch1_Forest_Lakeside_Tent_Interior.po:224` | (I guess salt doesn't work on moths.) ⏐ ...Oh man... | lacie (msgctxt, CONFIRMED) | C Profanity | P2 — awkward/minor drift | Stage2#4 score 7.5 | E/P contextual calibration, attribution-gated |
| PL45-V027 (Verified) | Hate that crap. | Benci benda menjijikkan itu. | `events_Ch1_Forest_Lakeside_Tent_Interior.po:176` | Get that shit away from me. ⏐ Alright alright geez! | lacie (msgctxt, CONFIRMED) | C Profanity | P2 — awkward/minor drift | Stage2#27 score 7.5 | E/P contextual calibration, attribution-gated |
| PL45-V028 (Verified) | I prefer "ambitious idiot". | Aku lebih suka "bodoh yang ambisius". | `events_Prologue_Global.po:111` | Stubborn idiot. ⏐ So... will you tell me where the letter is? | annie (msgctxt, CONFIRMED) | F Humor | P2 — awkward/minor drift | Stage2#12 score 7.6 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-V029 (Verified) | Look girlie, I hate doing shit for free. | Dengar, cewek, aku benci melakukan apa pun secara gratis. | `events_Ch1_Red_B1F.po:209` | ...? ⏐ Yep. It's a shortcut. | lacie (msgctxt, CONFIRMED) | C Profanity | P2 — awkward/minor drift | Stage1#9 score 7.8 | E/P contextual calibration, attribution-gated |
| PL45-V030 (Verified) | (I feel like I should have said more... Why am I so bad with words?) | (Rasanya aku seharusnya mengatakan lebih banyak... Kenapa aku seburuk ini dalam berkata-kata?) | `events_Ch1_Forest_Center.po:237` | See you. ⏐ (Sigh... I just have to make sure to say it next time we meet.) | aoi (msgctxt, CONFIRMED) | B Naturalness | P2 — awkward/minor drift | Stage2#21 score 7.97 | Native Speaker Test / temporal-anchor check, owner approval |
| PL45-S001 (Suspected) | The hell you got in your mouth? | Apa itu di mulutmu? | `events_Ch1_Global.po:291` | There you are! Finish cleanin' yet? ⏐ Spit it out! | lacie (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S002 (Suspected) | Ugh... the hell is this thing? | Ugh... benda apa ini? | `events_Ch1_Global.po:303` | Good girl! ⏐ Can't even tell anymore, you always make such a mess out of your food. | lacie (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S003 (Suspected) | What the hell did you do?! | Apa yang sudah kamu lakukan?! | `events_Ch1_Global.po:1648` | ...! ⏐ ...Uhh..! | aoi (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S004 (Suspected) | And who the hell are you anyway? | Dan kamu sendiri siapa? | `events_Ch1_Global.po:1722` | I'm fine. ⏐ You smell like a human. | alba (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S005 (Suspected) | Look at this shit. | Lihat kekacauan ini. | `events_Ch1_Global.po:1785` | Seriously. ⏐ What...? | milion (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S006 (Suspected) | It's all going to hell anyway. | Semuanya toh akan hancur. | `events_Ch1_Global.po:2065` | Why should I... ⏐ I sat on the floor holding the knife. | mk (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S007 (Suspected) | UGH WILL YOU AT LEAST SHUT THE HELL UP WHILE I'M TALKING!? | UGH BISA NGGAK KAU DIAM SETIDAKNYA SAAT AKU BICARA!? | `events_Ch1_Global.po:2786` | We won't be for long because this obnoxious brat is going to make me kill myself. ⏐ (Is he even saying anything?) | ch1_terrarium (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S008 (Suspected) | This is the funniest shit that happened all week. | Ini hal terlucu yang terjadi sepanjang minggu. | `events_Ch1_Global.po:3119` | I read it somewhere... ⏐ Sorry, sorry! | lacie (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S009 (Suspected) | What the hell are you waving that foot around for!? | Kenapa kamu melambaikan kaki itu!? | `events_Ch1_MK_B2F_Cages.po:19` | You about to start cleaning in here? ⏐ Did you cut it..? | unknown (no msgctxt, UNCERTAIN) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S010 (Suspected) | Don't mind Saki. She's not the bitch she pretends to be. | Jangan pedulikan Saki. Dia nggak semenyebalkan yang dia pura-purakan. | `events_Prologue_Club_Occult.po:285` | Got it. ⏐ We will probably go home soon. | prologue_girl1 (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S011 (Suspected) | GET THE HELL OUT!!! | PERGI DARI SINI!!! | `events_Prologue_Club_Occult.po:877` | WHAT HAVE YOU DONE!? ⏐ Get away from me! | prologue_girl1 (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S012 (Suspected) | WHAT THE HELL ARE YOU DOING TO HER!? | APA YANG KAMU LAKUKAN PADANYA!? | `events_Prologue_Club_Occult.po:917` | ...? ⏐ She cut... her hair... | prologue_girl3 (msgctxt, CONFIRMED) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S013 (Suspected) | What... the hell? Are you guys seeing what I'm seeing? | Apa... apaan? Kalian melihat apa yang kulihat? | `events_Prologue_Hallway.po:7` | The keyhole has vanished, making it impossible to pick. ⏐ Maybe it's a sign... | unknown (no msgctxt, UNCERTAIN) | C Profanity (suspected softening/drop) | P2 — awkward/minor drift | Pattern: EN profanity marker, no ID profanity/mild marker | E/P contextual calibration, attribution-gated |
| PL45-S014 (Suspected) | Well, I personally think you should have a bit of faith in him! But it's up to you. | Yah, menurutku pribadi kamu harus sedikit percaya padanya! Tapi terserah kamu. | `events_Ch1_Facility_B2F_Bathroom.po:196` | Huh... it's not like you to suggest something like that. ⏐ Well, I personally think you could go back and apologize. | hiro (msgctxt, CONFIRMED) | B Naturalness | P2 — awkward/minor drift | Twin of Stage2#37 menurutku pribadi | Native Speaker Test / temporal-anchor check, owner approval |

## 7. Positive Control Register
Selection: Stage 1/2 score ≥8.5 / named excellent adaptations. Do not modify; any future diff touching a control = stop + owner review.
| ID | EN | Current ID | Location | Speaker | Score | SHA-256 (EN+ID) |
|---|---|---|---|---|---|---|
| PL45-PC01 | (I....can't...move...) | (Aku.... nggak bisa... bergerak...) | `events_Ch1_Global.po:690` | lacie (msgctxt, CONFIRMED) | 9.3 | `b2e8d75e53a48f332e4afd41a1109f3c07dc692662c7a5c8d6547de43d43d765` |
| PL45-PC02 | IF YOU LET THAT SHIT FREE I'LL COME OUT AND KILL YOU BOTH MYSELF!!! | KALAU KAU LEPASKAN MAKHLUK SIALAN ITU, AKU AKAN KELUAR DAN MEMBUNUH KALIAN BERDUA SENDIRI!!! | `events_Ch1_Forest_Lakeside_Tent_Exterior.po:25` | unknown (no msgctxt, UNCERTAIN) | 9.0 | `2e87684a67d1459abc051b977791b2f8fce24075443b836777bb1d5ddf9df403` |
| PL45-PC03 | That night... I got cold feet, I guess. | Malam itu... aku ciut, kurasa. | `events_Prologue_Global.po:352` | kat (msgctxt, CONFIRMED) | 9.0 | `5ce56a45cecbb671f27e13723f471c6429005480bc6620e595450913bd5fe4a1` |
| PL45-PC04 | (What the... this girl startled the soul out of me...) | (Apa-apaan... gadis ini membuatku kaget setengah mati...) | `events_Ch1_Global.po:3576` | lacie (msgctxt, CONFIRMED) | 9.5 | `866465e8406570518ddb1788c4ba74986c43b7a918a50b69c33147f982b59da4` |
| PL45-PC05 | N-n-no thank you. | N-n-nggak, makasih. | `events_Ch1_Forest_Center.po:1181` | narrator (msgctxt, CONFIRMED) | 9.0 | `909cce9534f318628de554a30f74aa30841b7b56212fd40fb65e442b71734a92` |
| PL45-PC06 | (If he was a demon, he could've just used his powers to escape... right?) | (Kalau dia iblis, dia bisa saja memakai kekuatannya untuk kabur... kan?) | `events_Ch1_MK_B2F_Cages.po:206` | lacie (msgctxt, CONFIRMED) | 9.5 | `f4e2d08814c93fbbb9dd6944459205f3bbaba9101ebc09e1daa8f7c46e5f2695` |
| PL45-PC07 | You're a real bitch Kat, you know that? | Kamu benar-benar brengsek, Kat, tahu nggak? | `events_Prologue_Club_Occult.po:674` | prologue_girl1 (msgctxt, CONFIRMED) | 8.5 | `c0778dc57e447c9c311e4bd30defc774ab9de94a323d0f92988664078b847653` |
| PL45-PC08 | Ughh... why is life on such a high difficulty setting... | Ughh... kenapa hidup tingkat kesulitannya setinggi ini... | `events_Ch1_Global.po:2980` | narrator (msgctxt, CONFIRMED) | 9.0 | `cbd01bb11ce67690dc6dd698fa34ec718165f2c70e2c108e107ed46b191f1ccd` |
| PL45-PC09 | There's no need to get buddy-buddy. You won't be alive for long enough for us to meet again. | Nggak perlu sok akrab. Kamu nggak akan hidup cukup lama untuk kita bertemu lagi. | `events_Ch1_Red_B1F.po:404` | unknown (msgctxt, CONFIRMED) | 8.7 | `e03fc440267c79b2aba42e526f9c4b17f126121dfe827ad31f457a74f8d62fb6` |
| PL45-PC10 | This tree has had enough fish for today. | Pohon ini sudah cukup makan ikan untuk hari ini. | `events_Ch1_Forest_Center.po:946` | kozmo (msgctxt, CONFIRMED) | 9.1 | `01274be98aaee02ba4626fd1f4f7450c6e97cbc70f08ec1962e08893c62f320c` |
| PL45-PC11 | I'll be out of your hair now! | Aku nggak akan mengganggumu lagi sekarang! | `events_Prologue_Club_Occult.po:977` | prologue_girl1 (msgctxt, CONFIRMED) | 9.0 | `32c93f1776dea6e2c7de363cf8099cf463b62a9d44a4d599a9d43ca45310343a` |
| PL45-PC12 | You know, I'm actually okay with dying. | Tahu nggak, aku sebenarnya nggak masalah mati. | `events_Ch1_FairyRing_B1F_Entrance.po:126` | lacie (msgctxt, CONFIRMED) | 9.5 | `676d877b2ba71920984258aef4c3400cafe901a7b1a727110b4b7a8b4554a32d` |
| PL45-PC13 | But somehow he never falters. | Tapi entah bagaimana dia nggak pernah goyah. | `events_Ch1_Global.po:2426` | lacie (msgctxt, CONFIRMED) | 9.67 | `52545ce63339086f9affab230414acad6dd4f608a1b9bd5bed14fd88b47e4f8c` |
| PL45-PC14 | But then you can just leave me there. | Tapi kalau begitu kamu tinggal meninggalkanku di sana. | `events_Ch1_Facility_B2F_Hallway_East.po:28` | unknown (no msgctxt, UNCERTAIN) | 9.33 | `35e31d7454d6371e570921202f78e265246d6509a9f8cd460e2081fdbc1032ec` |
| PL45-PC15 | [color=green]xXOccultfanXx, 7 months ago[/color]\nyour wrong. If smt is in the ritual rules, you gotta respect it or else your toast. | [color=green]xXOccultfanXx, 7 bulan lalu[/color]\nkamu sala. Kalo ada sesuatu di aturan ritual, kamu harus menghormatinya atau kamu tamat. | `events_Ch1_Global.po:3388` | non-dialogue/system (events.Global.ch1_forums.choice.Check out the forums?, CONFIRMED non-speaker) | 8.8 | `271dcdb5517a5f8e6ecd1fadc3dd6694a3a933d6e00f243e47522286d5ca4dd0` |

## 8. Uncertain Cases
- ⏳ FUCK-tier peak (`What. The. FUCK.` → SIALAN, PL45-V26): contextual per owner decision, per-line owner call.
- ⏳ Attribution-uncertain profanity lines (no msgctxt in register): scene-register review only, no character-specific strengthening.
- ⏳ `bitch` about Saki (`events_Prologue_Club_Occult.po:285`, suspected register): speaker uncertain per Stage 4.2.
- ⏳ Vas/toples terminology: corpus shows consistent `vas` for vase; `toples` is jar — no verified inconsistency extracted, not a candidate without further evidence.
- ⏳ Suspected pattern candidates may be acceptable renderings (e.g. apa-apaan for what-the-hell in mild voices); classification is suspected, not verified.

## 9. Candidate Counts and Statistics
- Total candidates: 45 (Verified 30, Suspected 15). P0: 3, P1: 13, P2: 29. Positive controls: 15.
- Categories concentrate in idiom/slang, profanity calibration, naturalness/formal drift — consistent Stage 1 (8.04) / Stage 2 (7.70 hard samples).
- Corpus: 143 .po, 8,872 entries; candidates = 0.51% of entries. No whole-corpus claim.

## 10. Limitations
- Audits sampled 70/8,872 lines (<1%), hard-sample biased in Stage 2; pattern extraction bounded and marker-based, will miss idioms without markers and may flag acceptable lines.
- Speaker metadata absent for many entries; context is file-neighbour order, not proven play order/triggers.
- No runtime/width check, no regression, no sweep performed.

## 11. Owner Decisions Required
- ⏳ Approve P0/P1 scope for Phase 3 changelog (per-line EN/current/proposed/alternative), and whether P2 included.
- ⏳ FUCK-tier peak per strong-voice line.
- ⏳ Uncertain-attribution handling confirmation.
- ⏳ Regression as pre-build gate; build order vs logo 124%/credit restore (separate authorization).

---
Explicit statement: Stage 4.5 performed baseline backup + candidate extraction only. No translation edits, replacements, file/module/config modifications, sweep, regression, or APK build. Stop and wait for explicit owner authorization.
