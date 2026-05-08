from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from jose import JWTError

from src.infrastructure.security.jwt_service import JWTService


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        method = request.method

        if method == "OPTIONS":
            return await call_next(request)

        is_booking_route = path.startswith("/bookings")

        is_public_booking_list = (
            path == "/bookings/" and method == "GET"
        ) or (
            path == "/bookings" and method == "GET"
        )

        if not is_booking_route:
            return await call_next(request)

        if is_public_booking_list:
            return await call_next(request)

        authorization = request.headers.get("Authorization")

        if authorization is None:
            return JSONResponse(
                status_code=401,
                content={"detail": "Authorization header missing"},
            )

        if not authorization.startswith("Bearer "):
            return JSONResponse(
                status_code=401,
                content={"detail": "Invalid authorization format"},
            )

        token = authorization.replace("Bearer ", "")

        jwt_service = JWTService()

        try:
            payload = jwt_service.decode_token(token)

            request.state.user_id = payload.get("sub")
            request.state.user_email = payload.get("email")

        except JWTError:
            return JSONResponse(
                status_code=401,
                content={"detail": "Invalid or expired token"},
            )

        return await call_next(request)
