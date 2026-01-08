\# Showbay Python Backend Assessment



This project is a backend service built using FastAPI, PostgreSQL, and SQLAlchemy as part of the Showbay Python Backend Engineer take-home assessment.



The application allows users to store GitHub repository information and automatically fetch real-time data from the GitHub public API.



---



\## Tech Stack



\- Python 3.11+

\- FastAPI

\- SQLAlchemy

\- PostgreSQL

\- HTTPX

\- Pytest

\- Uvicorn



---



\## Features



\- Create a repository entry using GitHub repo details

\- Fetch real GitHub data (stars, forks, language)

\- CRUD operations (Create, Read, Update, Delete)

\- External API integration (GitHub API)

\- Proper error handling

\- Clean project structure



---



\## Project Structure



showbay\_backend/

│

├── app/

│   ├── main.py

│   ├── models.py

│   ├── schemas.py

│   ├── database.py

│   ├── github\_service.py

│   └── create\_tables.py

│

├── tests/

│   └── test\_api.py

│

├── .env.example

├── README.md

└── requirements.txt



---



\## Setup Instructions



1\. Clone Repository  

git clone <your-repo-url>



2\. Create Virtual Environment  

python -m venv venv  

venv\\Scripts\\activate  



3\. Install Dependencies  

pip install -r requirements.txt  



4\. Setup Environment Variables  

Create .env file using .env.example 



5\. Create Database Tables  

python -m app.create\_tables  



6\. Run Application  

uvicorn app.main:app --reload  



Swagger UI:  

http://127.0.0.1:8000/docs



---



\## External API Integration



GitHub public API is used to fetch:

\- Stars

\- Forks

\- Primary Language

\- Description



Endpoint:

https://api.github.com/repos/{owner}/{repo}



---



\## Testing



pytest



---



\## Assumptions \& Trade-offs



\- Public GitHub repositories only

\- No authentication required

\- PostgreSQL used for persistence



---



\## Future Improvements



\- Authentication and authorization

\- Pagination for GET APIs

\- Caching GitHub API responses

