from fastapi_clerk_auth import ClerkConfig, ClerkHTTPBearer
import os

clerk_config = ClerkConfig(
    jwks_url=os.getenv("CLERK_JWKS_URL"),
    auto_error=False,   # let request reach route for debugging
    leeway=60,         # tolerate small clock drift
    # verify_iat=False, # use only if needed for debugging
)

clerk_guard = ClerkHTTPBearer(
    config=clerk_config,
    debug_mode=True,
)
