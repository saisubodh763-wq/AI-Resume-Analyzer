\# AI Resume Analyzer \& Job Matching System



\## Project Overview

AI Resume Analyzer is a web-based application that analyzes PDF resumes and compares candidate skills with job descriptions. It identifies matched skills, missing skills, and provides resume improvement suggestions.



\## Features

\- PDF Resume Upload

\- Resume Text Extraction

\- Automatic Skill Extraction

\- Job Match Percentage Calculation

\- Matched Skills Identification

\- Missing Skills Identification

\- ATS-Style Resume Checks

\- Resume Improvement Suggestions

\- User-Friendly Interface



\## Technologies Used

\- Python

\- Flask

\- HTML

\- CSS

\- JavaScript

\- PyMuPDF



\## Project Structure

```text

AI-Resume-Analyzer/

├── app.py

├── ml/

│   ├── matcher.py

│   └── ats\_checker.py

├── templates/

│   ├── index.html

│   └── result.html

├── static/

│   ├── style.css

│   └── script.js

├── requirements.txt

└── README.md

```



\## Installation and Setup



1\. Clone the repository:

```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



2\. Open the project folder:

```bash

cd AI-Resume-Analyzer

```



3\. Create a virtual environment:

```bash

python -m venv venv

```



4\. Activate the environment on Windows:

```bash

venv\\Scripts\\activate

```



5\. Install dependencies:

```bash

pip install -r requirements.txt

```



6\. Run the application:

```bash

python app.py

```



7\. Open in browser:

```text

http://127.0.0.1:5001

```



\## How It Works

1\. Upload a PDF resume.

2\. Enter the target job description.

3\. Extract text from the uploaded resume.

4\. Identify skills from the resume and job description.

5\. Calculate the job match percentage.

6\. Display matched skills and missing skills.

7\. Provide ATS-style checks and improvement suggestions.



\## Future Enhancements

\- Machine Learning-based resume classification

\- Advanced NLP-based skill extraction

\- Job recommendations

\- User authentication

\- Cloud deployment



\## Author

B.Tech Computer Science and Engineering Student



