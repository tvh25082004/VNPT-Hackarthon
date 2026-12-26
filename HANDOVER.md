# Handover: BìnhDân-Gov (VNPT AI Hackathon 2026, Track 1, Đề 04)
Updated: 2026-12-26

## Goal
Submit the bilingual Round 1 proposal before 23:59 on 2026-12-26. If selected, build the MVP from 30/12/2026 to 02/01/2027.

## Next actions
1. Open the four files in `proposal/` in Microsoft Word and PowerPoint, check them, save the `.docx` from Word (the portal has rejected non-Word `.docx`), then upload. Topic number: 4.
2. If selected: collect the VNPT AI keys and follow the four-day plan in section 5.3 of the proposal.

## Bugs and risks
- `plan/` still cites Decree 13/2023. It was replaced on 2026-01-01 by Law 91/2025/QH15 and Decree 356/2025. The proposal is correct; `plan/` is not updated.
- `plan/` cites 16.5 million older people; no source was found. The proposal uses 14.2 million (2024, National Statistics Office).
- No user interviews have been done. The proposal says so.
- Impact baselines, SAM and SOM are team assumptions. The SOM reference is one commune (Sông Đốc).
- The competitor table comes from `plan/01` and was not re-checked system by system.

## State
- `proposal/`: 2 DOCX (10 pages each) and 2 PPTX (15 slides each). They passed schema validation and were reviewed as LibreOffice renders. Not opened in Microsoft Office (unverified).
- No application code exists. The phone screens are design mock-ups.

- Published to https://github.com/tvh25082004/VNPT-Hackarthon (public, branch `main`, remote `origin`). The source repo is remote `upstream`. History was restarted and the portal email in `views/` masked before publishing.

## Decisions
- MVP core is SmartReader, SmartBot and SmartVoice; eKYC and SmartUX support. The rules do not reward the number of APIs.
- Test set raised from 20 (plan) to 40 synthetic notices, 10 of them fake, because 5 fakes were too few.
- Differentiation is stated as "at least 7 of 10", recounted from the matrix. `plan/` says 60% and 80%.
- Circular 60/2026 is described as "may not be needed": it does not waive every document.

## Files changed
- `proposal/*.docx`, `proposal/*.pptx`: deliverables.
- `proposal/src/`: generators. `lib.js` draws figures, `deck.js` builds slides, `doc.js` builds the proposal.

## Commands
Copy `proposal/src/` to a scratch folder with npm `docx pptxgenjs react react-dom react-icons sharp jszip` and Python `pymupdf pillow`. Set `NODE_PATH` to its `node_modules` and `SK` to the pptx skill folder. Then: `node deck.js`, `bash render.sh figs_vi.pptx figs_en.pptx`, `python figs.py`, `node doc.js`.
