# FastAPI Backend API

A RESTful backend built with **FastAPI**, **PostgreSQL**, **SQLAlchemy ORM**, **Alembic**, **Docker**, and automated CI testing via **GitHub Actions**.

## Tech Stack
- **Framework:** FastAPI + Uvicorn
- **Database:** PostgreSQL + SQLAlchemy + Alembic
- **Auth:** JWT (OAuth2 Password Bearer) + Passlib/Bcrypt
- **Testing:** Pytest + FastAPI `TestClient`
- **DevOps:** Docker, Docker Compose, GitHub Actions CI/CD

## Prerequisites
- **Recommended:** [Docker](https://www.docker.com/) & Docker Compose installed (automatically sets up both the FastAPI server and PostgreSQL database—no manual PostgreSQL or pgAdmin installation required).
- **Optional (Manual local run without Docker):** Python 3.11+ and a running PostgreSQL server (you may optionally use pgAdmin or `psql` to inspect tables).

## Local Setup (Docker)
1. Clone the repository:
   ```bash
   git clone https://github.com/somnath1-beep/FastAPI
   cd <your-repo-folder>

2. Set .env file in project root directory
DATABASE_HOSTNAME=db
DATABASE_PORT=5432
DATABASE_USERNAME=postgres
DATABASE_PASSWORD=yourpassword
DATABASE_NAME=fastapi_db
SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

3. Build and start the containers:
    ```bash
    docker compose -f docker-compose-dev.yml up --build -d

4. Open interactive API docs at http://localhost:8000/docs.

5. End the containers:
    ```bash
    docker compose -f docker-compose-dev.yml down

## Running Tests Locally
- ```bash 
    pytest -v

## Deploying on Free Render + Running Alembic Without Paying

On [Render](https://render.com), the **free tier does not give you an interactive SSH shell** in the dashboard to type `alembic upgrade head` manually—that is why people think you have to pay to run Alembic.

**You do NOT need to pay.** Instead, you run `alembic upgrade head` automatically inside your **Start Command** right before `uvicorn` boots!

### Step-by-Step Free Render Deployment

1. **Create a Free PostgreSQL Database on Render:**
   * Click **New + $\rightarrow$ PostgreSQL** on [Render](https://dashboard.render.com).
   * Pick the **Free** instance type, create it, and copy the **Internal Database URL** (or its individual host, port, user, password, and database fields).
   * *(Note: Render's free Postgres database expires after 30 days on the free tier; for a permanent free Postgres database with no 30-day expiry, you can alternatively use [Neon](https://neon.tech) or [Supabase](https://supabase.com) and paste their connection string into Render's environment variables).*

2. **Create a Free Web Service on Render:**
   * Click **New + $\rightarrow$ Web Service** and connect your GitHub repository.
   * Choose **Runtime: Python 3** (or **Docker** if you want Render to use your `Dockerfile`).
   * **Build Command** (if using Python runtime):
     ```bash
     pip install -r requirements.txt
     ```
   * **Start Command (The Free Alembic Trick):**
     Chain Alembic before Uvicorn using `&&`:
     ```bash
     alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT
     ```
     *Why this works:* Every time Render deploys your app, it first executes `alembic upgrade head` against your Render database to apply all migrations automatically, and only starts `uvicorn` once migrations succeed.

3. **Add Environment Variables in Render:**
   * Go to your Web Service $\rightarrow$ **Environment** tab and add all keys your `app/config.py` expects (`DATABASE_HOSTNAME`, `DATABASE_PORT`, `DATABASE_USERNAME`, `DATABASE_PASSWORD`, `DATABASE_NAME`, `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`).
   * *(Tip: Make sure your `alembic/env.py` reads the database URL from `app.config.settings` rather than a hardcoded string in `alembic.ini`, so Alembic uses Render's environment variables automatically).*

4. **Connect GitHub Actions CD to Render (Optional):**
   * In Render $\rightarrow$ Web Service $\rightarrow$ **Settings $\rightarrow$ Deploy Hook**, copy the webhook URL, save it as a GitHub Secret `RENDER_DEPLOY_HOOK`, and in your `.github/workflows/*.yml` `deploy` job run:
     ```yaml
     - name: Trigger Render Deploy
       run: curl -X POST "${{ secrets.RENDER_DEPLOY_HOOK }}"
     ```

<ElicitationsGroup message="Need help wiring Alembic or starting the new project?">
  <Elicitation label="Configure alembic/env.py for Render" query="Show how to configure alembic/env.py to read database settings dynamically from app/config.py so alembic upgrade head works on Render."/>
  <Elicitation label="Start Step 1 of the Task Tracker API" query="Give me the folder structure and SQLAlchemy models (User, Project, Task) for the Task & Study Sprint Tracker API."/>
</ElicitationsGroup>
