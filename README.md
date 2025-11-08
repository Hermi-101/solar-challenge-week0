#Solar Challenge Week 0
Project Overview
This repository contains all work for the Week 0 challenge: rapid solar farm data analysis across Benin, Sierra Leone, and Togo. The main focus is on using Python to perform data cleaning, exploratory data analysis (EDA), and cross-country comparisons of solar potential, following best practices in reproducible research.

1.Installation and Setup

Clone this repository:

text
git clone https://github.com/Hermi-101/solar-challenge-week0.git
cd solar-challenge-week0
Create a virtual environment:

Using venv:

text
python -m venv venv

venv\Scripts\activate

source venv/bin/activate
Install dependencies:

text
pip install -r requirements.txt
Data files:

Do not add raw CSV files to the repository. Store them locally in a data/ directory (included in .gitignore).

Use only cleaned or processed data for analysis and visualizations.

Project Structure
solar-challenge-week0/
│
├── .github/
│   └── workflows/
│       └── ci.yml             # GitHub Actions workflow for CI
├── src/                       # Python scripts
├── notebooks/                 # Jupyter notebooks for EDA, analysis
├── requirements.txt           # Python dependencies
├── README.md                  # Project overview and instructions
└── .gitignore                 # Files/directories excluded from git


Usage

Run or explore analysis using notebooks in the notebooks/ folder.

Scripts in src/ automate recurring analysis or data processing tasks.

For more details, see notes and instructions at the top of each notebook.


Continuous Integration

Automated checks run on every push and pull request using GitHub Actions (.github/workflows/ci.yml).

Workflow steps:

Checkout code

Setup Python

Install dependencies via requirements.txt

Basic build checks (e.g., python --version)
Contributing
Create a feature branch (git checkout -b feature/your-feature)

Commit and push your work

Open a pull request for review before merging into main

Keep data files and local environment folders (e.g., venv/, data/) out of git

License

MIT License. See LICENSE file for details.

For any questions or support, open an issue or contact the repository maintainer via GitHub.