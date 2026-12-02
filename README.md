# Handwritten Text Recognition and Correction

Academic NLP project: English handwritten image → TrOCR transcription → dictionary-based spelling correction → downloadable text.

## Run locally
Install Python 3.10 or 3.11, open a terminal in this folder, then run:
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed in the terminal. The first recognition downloads pretrained model weights from Hugging Face; internet and sufficient RAM/disk are required. CPU works but is slower; CUDA GPU is optional. Upload a clear image with one line, or uncheck the single-line option for separate horizontal lines on plain paper. Protect names and technical terms if needed. Edit raw OCR text if necessary, review changes and download the corrected result.

## Google Colab
Open `notebooks/implementation.ipynb` in Colab, choose a GPU runtime if available, and follow the cells. Upload the project ZIP when prompted. Upload a real handwriting photo when prompted; the notebook prints actual outputs and optional reference-based metrics.

## Evaluation
Five unit tests were executed successfully using a mock dictionary, synthetic shapes and deterministic metric inputs. These do not establish OCR accuracy or real dictionary accuracy. No end-to-end inference was executed in the preparation environment (model weights and required libraries unavailable).

Run `python -m unittest discover -s tests -v` to repeat unit tests. Run `python evaluate.py` for actual OCR + correction evaluation of the included synthetic typography fixtures. For meaningful results, add your own real handwriting images to `sample_inputs/` and add rows to `manifest.csv` with literal transcription, intended corrected text and single-line flag. The script writes `sample_outputs/evaluation.csv` and prints macro-average CER/WER. Lower is better. Literal reference evaluates OCR; corrected reference evaluates the final task before and after correction. Do not claim synthetic results generalize to real handwriting.

## Resources
- TrOCR: https://huggingface.co/microsoft/trocr-base-handwritten
- Paper: https://arxiv.org/abs/2109.10282
- IAM dataset: https://fki.tic.heia-fr.ch/databases/iam-handwriting-database (model training provenance, not downloaded by this project)
- PySpellChecker: https://pyspellchecker.readthedocs.io/en/latest/
- Streamlit: https://docs.streamlit.io/

## Submission checklist
1. Fill actual member names, roll numbers and verified contributions in CONTRIBUTIONS.md and report/Report_source.md. The PDF includes the supplied student and faculty details; remaining group details and results are pending; regenerate it using `python build_report.py` (install reportlab first).
2. Run the app and notebook using real handwriting; save generated outputs and screenshots in sample_outputs. Add measured findings to the report and slides; regenerate the report.
3. Record the actual demonstration using video/recording_script.md, and add a shareable video URL to video/video_link.txt.
4. Create a repository on GitHub, upload this folder's contents (not the ZIP), commit, and copy the repository URL into the report, README and faculty form. Do not modify entries belonging to other groups.
5. Verify all links and update the report PDF on GitHub. Confirm late submission permission (original deadline 12 November 2026).

Repository URL: [ADD ACTUAL URL]
Video URL: [ADD ACTUAL URL]

## Submission details
- Student: Tanishk Nr Mamodia (2330349)
- Faculty: Suprava Patnaik
- Subject: Machine Learning for Language Processing
- Second group member and verified contributions: pending.
