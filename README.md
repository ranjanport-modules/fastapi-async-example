# CloudApi

A FastAPI application.

## Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository_url>
   cd CloudApi
   ```

2. **Set up virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Open in browser**
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs

## Docker Setup

1. **Build and run with Docker**
   ```bash
   docker-compose up --build
   ```

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
# FastAPI Configuration
PROJECT_NAME=CloudApi
DEBUG=True
```
