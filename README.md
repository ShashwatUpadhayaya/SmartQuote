# SmartQuote B2B Engine

A containerized B2B Quotation Engine built to automate and standardize complex pricing structures. The system features a decoupled architecture with a FastAPI backend, a persistent PostgreSQL database, and a Streamlit frontend.

### Tech Stack
* **Frontend:** Streamlit
* **Backend API:** FastAPI, Pydantic
* **Database:** PostgreSQL, SQLAlchemy
* **Deployment:** Docker, Docker Compose

---

### System Interface
![Quotation Interface](images/ui-result.png)
*Automated quotation generation applying tiered discount logic to baseline material costs.*

### API Architecture
![FastAPI Swagger Docs](images/api-docs.png)
*RESTful API architecture with strict Pydantic payload validation.*

---