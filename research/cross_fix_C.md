# Cross-fixes needed from other owners (key C)

- docs/21_economics.md, about line 267: the Mode 4 record for the citizen-facing assistant (TKL-NR-2101) should be marked "an illustrative record, superseded for the worked case by TKL-NR-2501 in Chapter 25", with usage mode Mode 1 Conversational assistants. Evidence: integration_notes F7, L3; Chapter 14 owner.
- docs/04_gpus.md, lines about 21, 68, 235, 238, 307, 355: "rack power not published" and "documented once, at about 120 kW" are wrong. Chapter 16 states GB200 NVL72 120 kW designed and GB300 NVL72 135 kW designed (NVIDIA Mission Control FAQ, source 839) and Vera Rubin NVL72 156, 187 and 227 kW for MaxLPS, MaxQ and MaxP (NVIDIA datasheet, source 840). The four 110 kW shelves are 440 kW nameplate, three required is 330 kW; neither is a load. Point to Chapter 16.
- docs/02_foundations.md: name the set behind "21.3 to 46.2 per cent" MFU (PaLM table and Llama 3); Chapter 13's 38 to 56 per cent is a wider set of table rows.
- docs/21_economics.md line ~193 and docs/23_operating_securing_and_retiring.md line ~267: "Meta 5.5 years" is cited to source 141 but is in neither source 141 nor 143; re-open the Meta filing or drop it. Chapter 21 line ~200: the quote should cite source 1147 and read "an increased pace". Chapter 21 should add why 1.15 USD per EUR and five years (integration_notes F9).
- docs/04_gpus.md: F1 as above.
