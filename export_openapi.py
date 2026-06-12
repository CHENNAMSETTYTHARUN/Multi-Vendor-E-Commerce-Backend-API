import json
from app.main import app

def export_openapi():
    with open("postman_collection.json", "w") as f:
        json.dump(app.openapi(), f)
    print("Exported OpenAPI schema to postman_collection.json")

if __name__ == "__main__":
    export_openapi()
