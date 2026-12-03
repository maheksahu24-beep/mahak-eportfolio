# Mahak Sahu — E-Portfolio

A starter personal E-Portfolio built with Streamlit.

## Run locally
1. Install Python.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload this project folder.
2. Open https://share.streamlit.io/
3. Connect GitHub and select this repository.
4. Set the main file path to `app.py`.
5. Deploy.

## Project structure

```text
mahak_eportfolio/
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   └── profile.jpeg
└── documents/
    ├── HUL_Financial_Health_Analysis.pptx
    ├── ThinkTank_Supply_Chain_Resilience.pptx
    └── ThinkTank_Analysis_Brief.pdf
```

## Updating your portfolio
- Edit profile details, email and LinkedIn URL near the top of `app.py`.
- Add or replace project details in the `PROJECTS` list in `app.py`.
- Put new images in `assets/` and project evidence in `documents/`.
- Commit and push the changed files to GitHub. Streamlit Community Cloud will redeploy the app.

## Notes
- The HUL project is presented as an individual foundational finance-learning project.
- ThinkTank is presented as a two-member competition project focused on research, quantification and strategic problem-solving.
- The competition outcome is described accurately: Round 1 and Round 2 cleared; Round 3 reached and presented; not a winning team.
- Add your resume as `documents/Mahak_Sahu_Resume.pdf` if you want a downloadable PDF resume button.
