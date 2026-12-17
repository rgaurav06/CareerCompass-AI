"""Run directly in a fresh process. Never use the configured user database."""
import os
import tempfile
from io import BytesIO
from pathlib import Path
from docx import Document
from fastapi.testclient import TestClient

def run(folder):
    os.environ.update(APP_ENV="test", DATABASE_URL="sqlite:///"+folder.as_posix()+"/test.db",
                      ADZUNA_APP_ID="", ADZUNA_APP_KEY="", YOUTUBE_API_KEY="")
    from app.main import app, engine
    from app import routes
    routes.UPLOAD_DIR = folder
    try:
        with TestClient(app) as client:
            assert client.get("/users/me").status_code == 401
            def login(email):
                data = dict(email=email, password="TestOnly983!")
                assert client.post("/register",json=dict(data,full_name="Demo User")).status_code == 201
                token = client.post("/login",json=data).json()["access_token"]
                client.headers["Authorization"] = "Bearer "+token
            login("demo@example.com")
            doc = Document()
            doc.add_paragraph("Demo User demo@example.com Skills Python SQL JavaScript React Git HTML CSS FastAPI Docker Education Computer Science Experience Developed web applications and REST APIs")
            stream = BytesIO()
            doc.save(stream)
            def upload(name):
                return client.post("/resume/upload", files={"file":(name,stream.getvalue())})
            assert upload("old.doc").status_code == 400
            path = "/resume/"+str(upload("sample.docx").json()["id"])
            for step in "parse extract-skills ats-analysis predict-career skill-gap-analysis learning-roadmap job-recommendations".split():
                r = client.post(path+"/"+step)
                assert r.is_success, (step,r.text[:300])
            for url in ["/dashboard/statistics","/resume/latest-analysis","/resumes/history",path+"/download-report"]:
                r = client.get(url)
                assert r.is_success,(url,r.text[:100])
            assert r.content.startswith(b"%PDF")
            login("other@example.com")
            assert client.get(path+"/download-report").status_code in (403,404)
            print("Workflow passed")
    finally:
        engine.dispose()

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder))
