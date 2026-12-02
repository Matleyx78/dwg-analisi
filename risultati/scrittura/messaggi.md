# Scrittura: messaggi degli scrittori

Scritto dalla CI. Notifiche di ACadSharp e righe di avviso o d'errore di `dwgrewrite` e `dxf2dwg`, con i numeri sostituiti da `#`, sommate sui file. I log per file sono in `log/`.

## ACadSharp, da DWG

| Messaggio | Volte | File |
|---|---|---|
| read Warning: Unlisted object with DXF name ACDBDETAILVIEWSTYLE has been read as an UnknownNonGraphicalObject | 52 | 52 |
| read Warning: Unlisted object with DXF name ACDBSECTIONVIEWSTYLE has been read as an UnknownNonGraphicalObject | 52 | 52 |
| read Warning: Unlisted object with DXF name ACDB_TEXTOBJECTCONTEXTDATA_CLASS has been read as an UnknownNonGraphicalObject | 6 | 3 |
| read Warning: XRecord with handle # reference with handle # not found. | 6 | 3 |
| read Warning: Unlisted object with DXF name ACDBASSOCPERSSUBENTMANAGER has been read as an UnknownNonGraphicalObject | 3 | 3 |
| read Warning: Unlisted object with DXF name ACDBPERSSUBENTMANAGER has been read as an UnknownNonGraphicalObject | 3 | 3 |
| read Warning: Unlisted object with DXF name LARGE_RADIAL_DIMENSION has been read as an UnknownEntity | 3 | 3 |

## ACadSharp, da DXF

| Messaggio | Volte | File |
|---|---|---|
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value # | 10660 | 52 |
| read None: [AcDbSectionViewStyle] Unhandled dxf code # with value # | 2236 | 52 |
| read None: [AcDbDetailViewStyle] Unhandled dxf code # with value # | 1612 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value GRIDFORMAT | 936 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value GRIDFORMAT_BEGIN | 936 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value -# | 936 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value GRIDFORMAT_END | 936 | 52 |
| read None: [AcDbTableGeometry] Unhandled dxf code # with value # | 327 | 3 |
| read None: [AcDbShHistoryNode] Unhandled dxf code # with value # | 309 | 3 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CELLSTYLE | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value TABLEFORMAT_BEGIN | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CONTENTFORMAT | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CONTENTFORMAT_BEGIN | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CONTENTFORMAT_END | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value MARGIN | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CELLMARGIN_BEGIN | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CELLMARGIN_END | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value TABLEFORMAT_END | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CELLSTYLE_BEGIN | 156 | 52 |
| read None: [AcDbCellStyleMap] Unhandled dxf code # with value CELLSTYLE_END | 156 | 52 |
| read None: [AcDbTableGeometry] Unhandled dxf code # with value #.# | 150 | 3 |
| read None: [AcDbShSweepBase] Unhandled dxf code # with value # | 147 | 3 |
| read None: [AcDbShHistory] Unhandled dxf code # with value # | 144 | 3 |
| read None: [AcDbModelDocViewStyle] Unhandled dxf code # with value # | 140 | 52 |
| read None: [AcDbModelDocViewStyle] Unhandled dxf code # with value Metric# | 140 | 52 |
| read None: [AcDbModelDocViewStyle] Unhandled dxf code # with value False | 104 | 52 |
| read None: [AcDbSectionViewStyle] Unhandled dxf code # with value False | 104 | 52 |
| read None: [AcDbTableGeometry] Unhandled dxf code # with value -# | 72 | 3 |
| read None: [AcDbShHistoryNode] Unhandled dxf code # with value #.# | 69 | 3 |
| read None: [AcDbEvalExpr] Unhandled dxf code # with value # | 54 | 3 |
| read None: [AcDbAssocPersSubentManager] Unhandled dxf code # with value # | 50 | 3 |
| read NotImplemented: NonGraphicalObject not supported read as an UnknownNonGraphicalObject: ACDBDETAILVIEWSTYLE | 49 | 49 |
| read Warning: [ACDBDETAILVIEWSTYLE] Unidentified subclass AcDbModelDocViewStyle | 49 | 49 |
| read Warning: [ACDBDETAILVIEWSTYLE] Unidentified subclass AcDbDetailViewStyle | 49 | 49 |
| read None: [AcDbDetailViewStyle] Unhandled dxf code # with value | 49 | 49 |
| read None: [AcDbDetailViewStyle] Unhandled dxf code # with value %<\AcVar ViewDetailId>% (%<\AcVar ViewScale \f "%sn">%) | 49 | 49 |
| read NotImplemented: NonGraphicalObject not supported read as an UnknownNonGraphicalObject: ACDBSECTIONVIEWSTYLE | 49 | 49 |
| read Warning: [ACDBSECTIONVIEWSTYLE] Unidentified subclass AcDbModelDocViewStyle | 49 | 49 |
| read Warning: [ACDBSECTIONVIEWSTYLE] Unidentified subclass AcDbSectionViewStyle | 48 | 48 |

## LibreDWG, da DWG

| Messaggio | Volte | File |
|---|---|---|
| Warning: Disabling MATERIAL handle | 100655 | 17 |
| Warning: AcDs schdat segment yet unhandled | 140 | 35 |
| Warning: AcDs _data_ segment yet unhandled | 71 | 35 |
| Warning: Expected a CODE # handle, got a # | 49 | 6 |
| Warning: | 18 | 9 |
| Warning: AcDs prvsav segment yet unhandled | 17 | 17 |
| Warning: Unstable Class object # ACDBPERSSUBENTMANAGER (#) #/# | 9 | 3 |
| Warning: Unstable Class object # ACSH_EXTRUSION_CLASS (#) #/# | 9 | 3 |
| Warning: Unstable Class object # ACSH_REVOLVE_CLASS (#) #/# | 9 | 3 |
| ERROR: bit_read_RC buffer overflow at # >= # | 9 | 1 |
| ERROR: bit_read_RC buffer overflow at #.# >= # | 9 | 1 |
| Warning: Unstable Class entity # LARGE_RADIAL_DIMENSION (#) #/# | 9 | 3 |
| Warning: Unhandled Class object # ACDBASSOCPERSSUBENTMANAGER (#) #/# | 6 | 3 |
| ERROR: bit_read_RC buffer overflow at #.# + # > # | 6 | 3 |
| Warning: Unknown Class object # TABLECONTENT (#) | 6 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-acis-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-blocchi-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-entita-base-#.dwg | 3 | 3 |
| ERROR: Too many sections: # | 3 | 3 |
| ERROR: Invalid entities # | 3 | 3 |
| ERROR: Invalid entities size #. Need min. # bits for HANDLE, have # at @#.# for BLOCK_HEADER. | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-grande-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-layout-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-non-gestiti-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-quote-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-quote-z-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-retini-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-simbolo-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-simbolo-contatto-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-solid-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-specchiati-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-testi-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-vuoto-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-xref-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-xref-parte-#.dwg | 3 | 3 |
| Re-reading created file <risultati>/scrittura/dwg/libredwg/da-dwg/dwg-versioni-rifiutate-#.dwg | 1 | 1 |

## LibreDWG, da DXF

| Messaggio | Volte | File |
|---|---|---|
| Warning: Skipped TABLECONTENT DXF code # (AcDbLinkedTableData) | 5109 | 3 |
| Warning: Object handle not found #/# in # objects of max # handles | 104 | 52 |
| Warning: Skipped TABLECONTENT DXF code # (AcDbFormattedTableData) | 30 | 3 |
| Warning: EVALUATION_GRAPH.nodes[#].nextid = # [BL #] != # | 18 | 3 |
| Warning: | 18 | 9 |
| ERROR: FIELD: Unexpected DXF code #, expected # for childval[i].value.data_double | 12 | 3 |
| ERROR: Invalid DXF code # for FIELD | 12 | 3 |
| Warning: Skipping failed object "FIELD", continuing | 12 | 3 |
| ERROR: FIELD.num_childs already set to # | 6 | 3 |
| Warning: Skipped TABLECONTENT DXF code # (AcDbLinkedData) | 6 | 3 |
| ERROR: dwg_dynapi_entity_set_value: Invalid ASSOCPERSSUBENTMANAGER field numassocsteps | 3 | 3 |
| ERROR: dwg_dynapi_entity_set_value: Invalid ASSOCPERSSUBENTMANAGER field numassocsubents | 3 | 3 |
| ERROR: Illegal subclass AcDbShSphere in object ACSH_SPHERE_CLASS | 3 | 3 |
| ERROR: Invalid DXF code # for ACSH_SPHERE_CLASS | 3 | 3 |
| Warning: Skipping failed object "ACSH_SPHERE_CLASS", continuing | 3 | 3 |
| ERROR: Illegal subclass AcDbShCylinder in object ACSH_CONE_CLASS | 3 | 3 |
| ERROR: Invalid DXF code # for ACSH_CONE_CLASS | 3 | 3 |
| Warning: Skipping failed object "ACSH_CONE_CLASS", continuing | 3 | 3 |
| Warning: Unhandled Class object # ACDBASSOCPERSSUBENTMANAGER (#) #/# | 3 | 3 |
| Warning: Unstable Class object # ACDBPERSSUBENTMANAGER (#) #/# | 3 | 3 |
| Warning: Unstable Class object # ACSH_EXTRUSION_CLASS (#) #/# | 3 | 3 |
| Warning: Unstable Class object # ACSH_REVOLVE_CLASS (#) #/# | 3 | 3 |
| ERROR: Invalid entities # | 3 | 3 |
| Warning: TABLE: unhandled code #, skipping rest of object | 3 | 3 |
| Warning: Unstable Class object # TABLECONTENT (#) #/# | 3 | 3 |
| Warning: Unstable Class entity # LARGE_RADIAL_DIMENSION (#) #/# | 3 | 3 |
| Warning: HATCH.num_seeds # but seeds NULL; force # | 3 | 3 |
| ERROR: ASSOCPERSSUBENTMANAGER: Unexpected DXF code #, expected # for "\"unknown_bl#\"" | 1 | 1 |
