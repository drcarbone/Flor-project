# FLOR FIS-compliant GitHub Pages website

This static website uses the FLOR logo and the MUR/FIS institutional signature provided in the communication materials.

## Publish on GitHub Pages

1. Create a GitHub repository.
2. Upload all files in this folder, keeping `index.html` in the repository root.
3. Go to Settings -> Pages.
4. Select Deploy from a branch, branch `main`, folder `/root`.
5. Save and wait for GitHub Pages to publish.

## Local preview

```bash
python -m http.server 8000
```

Open `http://localhost:8000`.

## Editing

- Website text: edit the `.html` files.
- Visual identity and layout: edit `assets/css/styles.css`.
- Project logo: replace `assets/img/logo-flor.jpg`.
- Institutional banner: replace `assets/img/banner-fis-full.png`.


## Research outputs section

The Outputs page includes dedicated sections for FLOR publications, software libraries, test cases and datasets, deliverables, experimental prototypes, news/events, selected scientific foundations, and an output policy describing the metadata to add for each result.


2026-07-07 update: Replaced MetroInd slides with PDF slides, corrected IMSA 2026 link to https://imsa2026.nimt.or.th, and verified distinct MetroInd4.0&IoT and MetroAutomotive conference URLs.

2026-12-06 update: Added the activity report that updates FLOR_Activity_Report_2026-10-15 with the keynote Systems Engineering Through Measurement, delivered by Paolo Carbone on 4 December 2026 at the 1st IEEE SYSCON LATAM conference, Universidad Tecnológica de Bolívar, Cartagena. The 15 October 2026 PDF was not in this repository, so the new issue carries forward the website dissemination record and adds that keynote. Files, in the same LaTeX style as the 15 October issue: REPORTS/2026-12-06/FLOR_Activity_Report_2026-12-06.tex and REPORTS/2026-12-06/FLOR_Activity_Report_2026-12-06.pdf.
