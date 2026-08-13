def run(request: str) -> dict:
    return {
        "status": "success",
        "skill": "example-skill",
        "message": "Example skill executed successfully.",
        "received_request": request
    }
