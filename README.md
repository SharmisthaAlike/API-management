## API Features:
1. GET / - Welcome/home endpoint with API documentation
2. GET /projects - Retrieve all projects with count
3. GET /projects/{id} - Get a specific project by ID
4. POST /projects - Create a new project
5. DELETE /projects/{id} - Delete a project by ID

## Run the API:
```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py
```

## Example requests:
```bash
# Get all projects
curl http://127.0.0.1:8000/projects

# Get specific project
curl http://127.0.0.1:8000/projects/1

# Create new project
curl -X POST http://127.0.0.1:8000/projects \
  -H "Content-Type: application/json" \
  -d '{"title":"AI Framework","tech":"PyTorch, FastAPI"}'

# Delete project
curl -X DELETE http://127.0.0.1:8000/projects/1
```

API docs present at: ``` http://127.0.0.1:8000/docs```