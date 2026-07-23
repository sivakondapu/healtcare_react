from fastapi import FastAPI, Request
from app.api.routes import router
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import os
from fastapi_clerk_auth import ClerkConfig, ClerkHTTPBearer
import uvicorn

load_dotenv(override=True)

clerk_config = ClerkConfig(
    jwks_url=os.getenv("CLERK_JWKS_URL")
)
clerk_guard = ClerkHTTPBearer(config=clerk_config)

app = FastAPI()

origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
origins = [origin.strip() for origin in origins]
print("🔥 LOADED CORS ORIGINS:", origins)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# @app.middleware("http")
# async def debug_auth(request: Request, call_next):
#     auth_header = request.headers.get("authorization")
#     session_cookie = request.cookies.get("__session")
#
#     print("\n--- DEBUG AUTH START ---")
#     print("METHOD:", request.method)
#     print("PATH:", request.url.path)
#     print("CONTENT-TYPE:", request.headers.get("content-type"))
#     print("AUTH HEADER PRESENT:", bool(auth_header))
#     print("SESSION COOKIE PRESENT:", bool(session_cookie))
#
#     if auth_header:
#         print("AUTH HEADER PREFIX:", auth_header[:30])
#         print("AUTH HEADER LENGTH:", len(auth_header))
#
#         if auth_header.lower().startswith("bearer "):
#             token = auth_header[7:]
#             print("BEARER TOKEN PRESENT:", bool(token))
#             print("BEARER TOKEN LENGTH:", len(token))
#             print("BEARER TOKEN FIRST 20:", token[:20])
#         else:
#             print("AUTH HEADER FORMAT INVALID")
#
#     if session_cookie:
#         print("SESSION COOKIE LENGTH:", len(session_cookie))
#         print("SESSION COOKIE FIRST 20:", session_cookie[:20])
#
#     response = await call_next(request)
#
#     print("RESPONSE STATUS:", response.status_code)
#     print("--- DEBUG AUTH END ---\n")
#     return response

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)