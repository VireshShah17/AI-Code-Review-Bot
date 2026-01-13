from fastapi import FastAPI, Request, HTTPException, Header
import hmac
import hashlib
from typing import Optional
from app.config import get_settings


# Initialize FastAPI app
app = FastAPI(title = "AI Code Review Bot")
settings = get_settings()


# Verify GitHub webhook signature
def verify_github_signature(payload: bytes, signature: str) -> bool:
    if not signature:
        return False
    
    hash_object = hmac.new(
        settings.github_webhook_secret.encode('utf-8'),
        msg = payload,
        digestmod = hashlib.sha256
    )

    expected_signature = 'sha256=' + hash_object.hexdigest()

    return hmac.compare_digest(expected_signature, signature)


@app.get("/")
async def root():
    return {"message": "AI Code Review Bot is running.", 
            "status": "Healthy",
            "app_name": settings.app_name
        }


# Handle GitHub webhook events
@app.post("/webhook")
async def github_webhook(request: Request, x_hub_signature_256: Optional[str] = Header(None), x_github_event: Optional[str] = Header(None)):
    # Get raw body for signature verification
    body = await request.body()

    if not verify_github_signature(body, x_hub_signature_256):
        raise HTTPException(status_code = 401, detail = "Invalid signature")
    
    # Parse JSON payload
    payload = await request.json()
    # Log the event
    print(f"Received GitHub event: {x_github_event}")

    # Handle pull request events
    if x_github_event == "pull request":
        action = payload.get("action")
        pr_number = payload["pull_request"]["number"]
        repo_name = payload["repository"]["full_name"]

        print(f"Pull Request #{pr_number} in {repo_name} - Action: {action}")

        # We'll implement AI code review logic here later
        if action in ["opened", "synchronize", "reopened"]:
            # Placeholder for AI code review logic
            print(f"Triggering AI code review for PR #{pr_number} in {repo_name}")
    
    return {"status": "received"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host = "0.0.0.0", port = 8000)
