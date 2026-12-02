# Esperimenti: varianti dei DWG scritti da ACadSharp

Scritto dalla CI (`bench/experiments/run.py`), per il secondo giro con AutoCAD (`docs/analisi.md`, § 4.3). Ogni variante cambia una cosa sola rispetto a un file del passo 3; si aprono con lo stesso script del passo 4 (apertura, `AUDIT` senza correggere, DXF 2018). Lo stesso elenco, con gli SHA-256, è in [elenco.json](elenco.json).

| Variante | Che cosa | Se l'ipotesi è giusta |
|---|---|---|
| `classi-zero` | ACadSharp da DWG, con le versioni di tutte le classi a 0 (come da DXF) | se le classi a 0 bastano a far rifiutare il file, non si apre |
| `dxf-classi-originali` | ACadSharp da DXF, con le versioni delle classi prese dal DWG originale | se la causa sono le classi a 0, si apre |
| `blocchi-nessuna` | ACadSharp da DWG di dwg-blocchi, senza togliere niente (controllo) | non si apre, come nel passo 4 |
| `blocchi-senza-minsert` | ACadSharp da DWG di dwg-blocchi, senza il MINSERT | si apre se la causa è il MINSERT |
| `blocchi-senza-attributi-multiriga` | ACadSharp da DWG di dwg-blocchi, senza attributi e definizioni su più righe | si apre se la causa sono gli attributi su più righe |
| `blocchi-senza-attributi` | ACadSharp da DWG di dwg-blocchi, senza nessun ATTRIB negli inserimenti | si apre se la causa sono gli attributi degli inserimenti |
| `blocchi-senza-annidati` | ACadSharp da DWG di dwg-blocchi, senza inserimenti dentro altri blocchi | si apre se la causa sono i blocchi annidati |

| File | Byte | SHA-256 | Tolti |
|---|---|---|---|
| `esperimenti/dwg/classi-zero/dwg-vuoto-2010.dwg` | 18698 | ff5194baff70f075d8f124d8a267ab1ce773a064a264f943931ed1e7d597fd3c |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2010.dwg` | 16447 | cb740dc8d9e11d8a3dceec659c5f3023f73c34131d328605c6ff7720719c6058 |  |
| `esperimenti/dwg/classi-zero/dwg-vuoto-2013.dwg` | 12974 | 02bd2621e221886b8ae5c9cd513ecd4e3562b79e50adb2c321148c3d6af16803 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2013.dwg` | 12267 | 2d851903028f4912978f58048bc1260dd2a2b2090be4b5286370fae28f174b90 |  |
| `esperimenti/dwg/classi-zero/dwg-vuoto-2018.dwg` | 12171 | c2de9bce8657a4f820f48a447f9ccb80f65b9b08d8c294ce214dfda01e94b66d |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-vuoto-2018.dwg` | 11501 | 95750e315a0ac44983d62bd828f2f4983929b1bab59b09bec239e180d0354752 |  |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2010.dwg` | 22664 | de6073805b8cb5b10f1b6ec7f69c2e4efd2c2187243a30db2d15700cc48ac296 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2010.dwg` | 17988 | 11bea0b329ed00d7e7bce595b1f2299d78a8ff6ac0ec5b6420491bcb155f48ed |  |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2013.dwg` | 14222 | 9424e50a56f5b68355248a0a3e2ec258b193694f81f816d2d9b2921db38750e3 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2013.dwg` | 13549 | aed6586047b530bc543b7262db1eed9848b80899cbef6dce8448719a2d5ac487 |  |
| `esperimenti/dwg/classi-zero/dwg-entita-base-2018.dwg` | 13454 | 5bef82f7c1c9e91979e33ca1f85a79d6ba0ad793a3d3066fe5ea3e62651e4264 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-entita-base-2018.dwg` | 12813 | 631b91668b0ca2ec40ddb6ba9e41ec8e384d3cd6d8c3e3924416360b4a525ea9 |  |
| `esperimenti/dwg/classi-zero/dwg-testi-2010.dwg` | 26633 | 7f2f241dca54718a710739f52c62fab8dd9407c24028948e9660103e93e88d77 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2010.dwg` | 21282 | 4967639f55cd4a160bf9efbb507430881752c9a1eebfa82e4f0c23d92c97a4cf |  |
| `esperimenti/dwg/classi-zero/dwg-testi-2013.dwg` | 17134 | 3c7463754f44349d900fd2ceb1d248e1ea24c07de0ccfa16a9662e56f96f13e3 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2013.dwg` | 16397 | c78e15bf5ae87d76404cd11aadff68c84521f828d6ad85d227c274e0a6fb271a |  |
| `esperimenti/dwg/classi-zero/dwg-testi-2018.dwg` | 15566 | 9d0beeba7bca69ac86c708d106c58f775f6e762800d1c2235102167419a40035 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-testi-2018.dwg` | 14893 | 156532da98412a1e2e331aeb4f3edb169d18fea34b3ffaf881a2d0076497c77e |  |
| `esperimenti/dwg/classi-zero/dwg-quote-2010.dwg` | 39063 | f8116239788857e49edb0091d4e89d2863074f7dd09e703fac86bb4dde81c692 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2010.dwg` | 32649 | e585f5303df6017b7e2bcf714f1cec242b04a525e03ed8e6d0ab50f47c0b6cc9 |  |
| `esperimenti/dwg/classi-zero/dwg-quote-2013.dwg` | 28923 | 5d9240f347f237157a78ec5a3f229a4dafbbd1f299560f120abc7e45398f3937 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2013.dwg` | 28347 | 000bb0d54be42867cc25bfbec800ce63ffece37f9b3f26ce5cc069c1308f7482 |  |
| `esperimenti/dwg/classi-zero/dwg-quote-2018.dwg` | 28824 | b56e1019ea0588e6b8188d2c3940990175803f614de372eee4d2e259c15579b9 |  |
| `esperimenti/dwg/dxf-classi-originali/dwg-quote-2018.dwg` | 28088 | 0a18b3a0b9a834225e788cb9b349e801e399ed949612e9b57784701dd6ca0bad |  |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2010.dwg` | 27373 | 30f8ea99b3f9358fa17b1f0a2ddee382178a8ea86fe9329c7fcc46e46a39914d |  |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2010.dwg` | 27409 | 18c15368fcddb3a808cec2ddc805875d34625ff82d82a42de2e5f4bfe060804c | MINSERT ×1 |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2010.dwg` | 27373 | da2b934ee428a560979871c816c26401c923ce2aeb4b8a98c68b8ca0d6d4cf8a |  |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2010.dwg` | 26829 | c06bff0e7488a5dd95dcc7f4c04ce8e39546139f1196468b062ef3de1dd9347a | ATTRIB ×14 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2010.dwg` | 27308 | 19c52f5e69aa7441fc34d636187881575faf6ee3516cc64855b9f0a769c5aaeb | INSERT ×3 |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2013.dwg` | 17389 | 0cb1134329f32ab9fb3a3765d1b6a0a7ad9f3c5d65b2955ced3d6fa30f5d5990 |  |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2013.dwg` | 17325 | 4fe05bc4a1fc39ea9e917da315e3fec668b8829cc843b5140689373e9e355786 | MINSERT ×1 |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2013.dwg` | 17389 | f874861bc15da2098accb0fe9fb36c95fc231ffef96cf2f066857e180b7e752f |  |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2013.dwg` | 16271 | afa7d8aaea7f8149a4582c27e81b8385c03d478cbb20376603b21a04a31c9a8a | ATTRIB ×14 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2013.dwg` | 17261 | 17a0d67025291464504895702b94e94567061b2519e282ce29026938f1135881 | INSERT ×3 |
| `esperimenti/dwg/blocchi-nessuna/dwg-blocchi-2018.dwg` | 16079 | 21d1c27a12874393230ff093799ee6a80a55386ac2d53415b582129e60618d1f |  |
| `esperimenti/dwg/blocchi-senza-minsert/dwg-blocchi-2018.dwg` | 16015 | 0cdf3a2d4051893f36aa7c9de044087f95d4252ea2d8dbabd2602e8e5bd2f72a | MINSERT ×1 |
| `esperimenti/dwg/blocchi-senza-attributi-multiriga/dwg-blocchi-2018.dwg` | 15472 | e5527906922c795005910885bfcfb855fbff90541a457a79104cc69d52128758 | ATTDEF ×1, ATTRIB ×2 |
| `esperimenti/dwg/blocchi-senza-attributi/dwg-blocchi-2018.dwg` | 15152 | 53e58734d30af2745813f2e3996955360222634405791664594ddf83cfad4535 | ATTRIB ×12 |
| `esperimenti/dwg/blocchi-senza-annidati/dwg-blocchi-2018.dwg` | 15951 | eeb95ebd3953b071a42732b7f0e5338d69746e29a5c1053d0917a134e76a93ab | INSERT ×3 |
