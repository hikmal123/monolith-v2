import traceback
import sys
from fastapi.testclient import TestClient
from main import app

try:
    client = TestClient(app)
    response = client.get("/")
    if response.status_code != 200:
        print("Status code:", response.status_code)
        print("Response:", response.text)
    else:
        print("Success!")
except Exception as e:
    print("Exception during GET /:")
    traceback.print_exc()
