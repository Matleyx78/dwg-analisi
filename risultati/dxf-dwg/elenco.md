# Prova DXF → DWG: ACadSharp con il segnaposto

Scritto dalla CI (`bench/dxfdwg/run.py`). ACadSharp legge il DXF gemello di ogni disegno e lo scrive in DWG, ridando al dizionario `ACAD_PLOTSTYLENAME` i segnaposto e il valore predefinito del DWG originale, con gli stessi nomi e handle: la sola causa che AutoCAD ha indicato per i DXF → DWG di ACadSharp (`docs/analisi.md`, § 4.4). Senza `dwg-blocchi` (il `MINSERT`) e `dwg-versioni-rifiutate`. Si aprono con lo stesso script del passo 4; lo stesso elenco, con gli SHA-256, è in [elenco.json](elenco.json).

«Mancanti» sono gli oggetti del DWG originale, letto da ACadSharp, che non ci sono nel documento letto dal DXF: prima e dopo la correzione.

| File | Byte | SHA-256 | Aggiunti | Mancanti prima | Mancanti dopo | Note |
|---|---|---|---|---|---|---|
| `dxf-dwg/dwg/segnaposto/dwg-acis-2010.dwg` | 33647 | f93a824c04b5e1a0713a2301d4a30eba4d09fbb80e4bdf6c7cf89aa578bcf7a9 | Normal=F | ACDBPLACEHOLDER ×1, APPID ×1, DICTIONARY ×33, XRECORD ×34 | APPID ×1, DICTIONARY ×33, XRECORD ×34 |  |
| `dxf-dwg/dwg/segnaposto/dwg-acis-2013.dwg` | 28736 | ada4e48a07a69a63b2667eeea981aadcfbaf7f05eb2e4ae894a6eec9ebe214b2 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×8 | DICTIONARY ×7, XRECORD ×8 |  |
| `dxf-dwg/dwg/segnaposto/dwg-acis-2018.dwg` | 27805 | 30e5c9503ab2905629d63f9748db772b6915639132da187b90832891afa74f03 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2010.dwg` | 18114 | 76f5d010c24ecf33f849a6d0e7258fd961b81f3d82dfdce807d424c49073ba1e | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2013.dwg` | 13614 | 31d61022c6b03d38f9a0d189aa53d0e73e37105ee450653e297dce59660d2f35 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-entita-base-2018.dwg` | 12846 | bfc656636b8d826b2bc3ceedc2db83b1d3e51abcf9bba912cd754bf832d94aac | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2010.dwg` | 2247974 | 4556c3ddee6c5569787dba56be9b125f25f1652ccdb563c6b66fa815e46d1172 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2013.dwg` | 2268813 | b7141b140de350990d03136b87270d2444d31f220f8ae5182c704008636cb5fd | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-grande-2018.dwg` | 2267985 | 8523e175c5773b349f74a9f98fc5090d125e1e7fbb8e9fd82acfd0e4d9ed64c4 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2010.dwg` | 19653 | c09eb8b7ef0e1d5ebd48a5132ab0aca8589ec8757e4ec32bd4a4edab7a00686a | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×35, XRECORD ×35 | DICTIONARY ×35, XRECORD ×35 |  |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2013.dwg` | 14702 | c1ac3d8fb4d0fa245d7bdc8c3f77569d8158e3e7a6be7522e8429f5f41b71728 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-layout-2018.dwg` | 13870 | e8373fab63dc7dcd032ca68163fbe5e44c0904e0b4d9ad461da113866fae140d | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2010.dwg` | 22024 | 2bb66009d9d9a9743561dc0fafef90a4e01bee80b3a353b2f0c7b0df190d3fd8 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×35, DIMSTYLE ×1, XRECORD ×36 | DICTIONARY ×35, DIMSTYLE ×1, XRECORD ×36 |  |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2013.dwg` | 17135 | 2b1a3c60b595df7ed7a1b4e2271a450c7ec76312b742ca4ee2cbcf3b8c4b1d8f | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×8, DIMSTYLE ×1, XRECORD ×9 | DICTIONARY ×8, DIMSTYLE ×1, XRECORD ×9 |  |
| `dxf-dwg/dwg/segnaposto/dwg-non-gestiti-2018.dwg` | 16496 | 1ff35f7dd131f94e2e22aa1c875f8841e628b717c484ee50f4eb1e556f212967 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×3, DIMSTYLE ×1, XRECORD ×2 | DICTIONARY ×3, DIMSTYLE ×1, XRECORD ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2010.dwg` | 32716 | 8e871fb70adcf45ee4c34983d30541d9a096115194b402ae352d98d42fa4ed9e | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, DIMSTYLE ×1, XRECORD ×33 | DICTIONARY ×33, DIMSTYLE ×1, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2013.dwg` | 28444 | 5e48644ed6ab33c3d46bdee33188a69901ac90d1e3764301004f17634a6c0cdc | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, DIMSTYLE ×1, XRECORD ×7 | DICTIONARY ×7, DIMSTYLE ×1, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-2018.dwg` | 28153 | ebad66146804618b10bfeedcdab2279f80358d43543f139cb4fb14422ae1321e | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2, DIMSTYLE ×1 | DICTIONARY ×2, DIMSTYLE ×1 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2010.dwg` | 17670 | a80a7dfba61e8c203b57a2081568ca608e078785419eaaf95642a647e830f254 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2013.dwg` | 13198 | 083b2f1aad10761062857bd2efea7f4abaf0bb0c3d1441d959efb8db8eafc08d | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-quote-z-2018.dwg` | 12430 | 758d98e176ffaea40bd64716869fd0fe58f26a38eea0431ea19914710d666420 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2010.dwg` | 20830 | 7ff703ed9712b44d3be7332de008a85520ca794802c2b4bc3900255ba0dc9050 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2013.dwg` | 16015 | 964f31ec4cf1fe6216b3fcbd3a39a4443fb94bff1a8ca9e0974cdc948e0bda29 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-retini-2018.dwg` | 15215 | 1e8e475e6a74d3affdac0243803fa1cefe608e315c3fea3132408d07c3477525 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2010.dwg` | 18438 | f510f423ea75373f17c0bb8d1aa9a259efc09578e34dbf8dca306bb951df0778 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, SEQEND ×3, XRECORD ×33 | DICTIONARY ×33, SEQEND ×3, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2013.dwg` | 13711 | c0d1bd3b7a3b3ae15105f86ba1e6667bfc3dcece58922dafae206b98a054bc61 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, SEQEND ×3, XRECORD ×7 | DICTIONARY ×7, SEQEND ×3, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-2018.dwg` | 12911 | f447fafa5c33d8ab78f10f862fef3fd991959417e7194e8ea67387addcb8e61d | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2, SEQEND ×3 | DICTIONARY ×2, SEQEND ×3 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2010.dwg` | 17510 | dd6bd7badec1aafdc4f871fb1c275bacf37e3c48d66698ce8bece0d9cd4b095e | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2013.dwg` | 12974 | 07eac223f9cc951f8de0df588f5d7c36a88e376c328da0bab4037824191e1e85 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-simbolo-contatto-2018.dwg` | 12174 | 4c678d46b5bd42f65b19d1b3297f9e4f9f48627dd9edb1d43e0ddd603165e25d | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2010.dwg` | 17574 | fbc6fcc85f1ad2a8c1137385de7cb9dab903264d0ce182a3b187d98d7f7ce74d | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2013.dwg` | 13135 | a9f29632dd27aae07938c477080a23b0862304f773d73fa5e0a99166a0148331 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-solid-2018.dwg` | 12332 | 82b5695fdb45758edced27ac1e4304116a2c45ef96754fd91245af6d36b88b82 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2010.dwg` | 18021 | 734d07b5ba5714b632524bfc9ea39b0a537c35db765146265e2a5c91bda7b152 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2013.dwg` | 13614 | 339e2f519b375a4755890ad410c188bb4b4bccc46ec39b07ad2ccc434d5c8d12 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-specchiati-2018.dwg` | 12814 | 9e33476bb8975c034733f3edef1a1c9360d2d8e547483562fc5b423e4d453adc | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2010.dwg` | 21415 | 33cfda51ce65cfd932f106a04205413bda082bd0ac656c6375f30e0674c91285 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×34, LINE ×1, MTEXT ×2, XRECORD ×36 | DICTIONARY ×34, LINE ×1, MTEXT ×2, XRECORD ×36 |  |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2013.dwg` | 16462 | 09efd268bffe0db11ebac2cbba0d4d479a116e83bae68fc2e2f8d1967a313627 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×8, LINE ×1, MTEXT ×2, XRECORD ×10 | DICTIONARY ×8, LINE ×1, MTEXT ×2, XRECORD ×10 |  |
| `dxf-dwg/dwg/segnaposto/dwg-testi-2018.dwg` | 14926 | 77bb6f8083dac8c8b31074ea86aef05e080dee7740f22cf6a49c06aeaddc16bd | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2010.dwg` | 16542 | 7c48d4870be4734d05ecfb15932796c1cbe9118b71b6fe17c64f4ee318a20dbc | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2013.dwg` | 12331 | e11cc26c0ad7270f37fd293f6081a553d4efa59fa51b242fecbeffc601b570bc | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-vuoto-2018.dwg` | 11534 | 7d5769ca84b1d5dfc7cdf9c13155044cea3115d8ae0e0452d0d127557815a640 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2010.dwg` | 18021 | f5a07928133b12c53d9dd0e254dbd54c32911b5043355b8178dbbbec290a5cdc | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2013.dwg` | 13358 | ab38c40124aff56df145c3d346b9a003af8643cd559cb9c271baedfd688bb6d4 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-2018.dwg` | 12590 | 97f031830cbf00e6c5f7f092b5d389a5de4faa87eed1e04e1cff98c72b5ee038 | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2010.dwg` | 17604 | 22c6ebe2db51360476586b5405c822727ca40c2805f9dfe4a0e952a5620a7bec | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×33, XRECORD ×33 | DICTIONARY ×33, XRECORD ×33 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2013.dwg` | 13006 | 2621a9029c77a576f500f5e1747e4bdd27b5d6530b95476d347a220b1a6961eb | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×7, XRECORD ×7 | DICTIONARY ×7, XRECORD ×7 |  |
| `dxf-dwg/dwg/segnaposto/dwg-xref-parte-2018.dwg` | 12238 | 4ab592b105d3c61c301ce947195ed704139af703ff755432da919c8a76a198ad | Normal=F | ACDBPLACEHOLDER ×1, DICTIONARY ×2 | DICTIONARY ×2 |  |
