# College Enquiry Assistant (Streamlit starter)

## Features
- 100+ starter FAQs across admissions, courses, fees, placements, infrastructure, games/events, feedback, exams and safety.
- Chat-style interface.
- Simple local question matching.
- No API key required.
- Placeholder answers are clearly marked for college-specific editing.

## Windows setup (PowerShell)
Open PowerShell in this project folder and run:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Windows setup (Command Prompt / CMD)
```bat
py -3.10 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Update college information
Edit `data/faqs.json`. Each entry has:
- `category`
- `question`
- `answer`

Replace every placeholder with verified information: actual fee structure, placement statistics with batch/year, official contacts, course list, hostel/transport details, policies and URLs. Do not publish unverified claims.

## Common dependency fixes
- `streamlit is not recognized`: activate `.venv`, then run `python -m pip install -r requirements.txt`.
- `No module named streamlit`: run `python -m pip install streamlit` inside the activated environment.
- Wrong Python version: check `python --version`; use Python 3.10 or 3.11 for this starter.
- Activation is blocked: use the PowerShell execution-policy command above, or use CMD activation.
- Port already in use: run `streamlit run app.py --server.port 8502`.

## Important
This first version is a local FAQ retrieval chatbot, not a generative AI chatbot. It does not store personal information or send data to a server. Add a proper privacy notice and secure backend before collecting student feedback or contact details.
