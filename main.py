from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Project Management API", version="1.0.0")

# Sample database
projects = [
    {
        "id": 1,
        "title": "Self-Healing 5G Framework",
        "tech": "Open5GS, UERANSIM, Grafana"
    }
]

# Request model
class Project(BaseModel):
    title: str
    tech: str

# GET endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to the Project API",
        "version": "1.0.0",
        "endpoints": {
            "GET /projects": "Get all projects",
            "GET /projects/{id}": "Get a specific project",
            "POST /projects": "Create a new project",
            "DELETE /projects/{id}": "Delete a project"
        }
    }

# GET all projects
@app.get("/projects")
def get_projects():
    return {
        "count": len(projects),
        "projects": projects
    }

# GET a specific project by ID
@app.get("/projects/{project_id}")
def get_project(project_id: int):
    for project in projects:
        if project["id"] == project_id:
            return {
                "success": True,
                "project": project
            }
    raise HTTPException(
        status_code=404,
        detail=f"Project with ID {project_id} not found"
    )

# POST new project
@app.post("/projects")
def add_project(project: Project):
    if not project.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )
    
    if not project.tech.strip():
        raise HTTPException(
            status_code=400,
            detail="Tech stack cannot be empty"
        )

    new_project = {
        "id": max([p["id"] for p in projects]) + 1 if projects else 1,
        "title": project.title.strip(),
        "tech": project.tech.strip()
    }

    projects.append(new_project)

    return {
        "message": "Project added successfully",
        "success": True,
        "project": new_project
    }

# DELETE a project
@app.delete("/projects/{project_id}")
def delete_project(project_id: int):
    for i, project in enumerate(projects):
        if project["id"] == project_id:
            deleted = projects.pop(i)
            return {
                "message": "Project deleted successfully",
                "success": True,
                "deleted_project": deleted
            }
    raise HTTPException(
        status_code=404,
        detail=f"Project with ID {project_id} not found"
    )

# Error handler
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    return {
        "success": False,
        "error": "An unexpected error occurred",
        "detail": str(exc)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)