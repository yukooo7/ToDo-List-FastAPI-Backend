import logging
import os
from typing import Any, Optional

from fastapi import Request
from fastapi.responses import JSONResponse, Response
from sqlalchemy.exc import SQLAlchemyError
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette import status
from jose import jwt, JWTError


logger = logging.getLogger(__name__)


SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "your-super-secret-key")
ALGORITHM = os.environ.get("JWT_ALGORITHM", "HS256")

class PanicCatcherMiddleware(BaseHTTPMiddleware):
    """
    1. Промежуточное ПО для перехвата неявных ошибок (БД, Internal Server Errors).
    """
    async def dispatch(self, request: Request, call_next: Any):
        try:
            response = await call_next(request)
            return response
        except SQLAlchemyError as error:
            logger.exception(
                "Database error during request processing",
                extra={"path": request.url.path},
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": {
                        "type": "database_error",
                        "message": "Database operation failed.",
                        "detail": str(error),
                    }
                },
            )
        except Exception as error:  
            logger.exception(
                "Unhandled error during request processing",
                extra={"path": request.url.path},
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": {
                        "type": "internal_error",
                        "message": "Unexpected server error.",
                        "detail": str(error),
                    }
                },
            )


class AuthMiddleware(BaseHTTPMiddleware):
    """
    2. Промежуточное ПО для аутентификации по Bearer JWT токену 
       и сохранения user_id в request.state.
    """
    
    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        
        public_paths = [
            "/auth/login", 
            "/auth/register",
            "/docs",
            "/openapi.json"
        ]
        
        if request.url.path in public_paths or request.url.path.startswith("/static"):
            response = await call_next(request)
            return response

        auth_header: Optional[str] = request.headers.get("Authorization")
        
        if not auth_header or not auth_header.startswith("Bearer "):
            return self._unauthorized_response("Bearer token required")
        
        token = auth_header.split(" ")[1]
        
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("sub")
            
            if user_id is None:
                return self._unauthorized_response("Token has no user ID")

            request.state.user_id = int(user_id) 

        except JWTError:
            return self._unauthorized_response("Invalid or expired token")
        except Exception:
            return self._unauthorized_response("An authentication error occurred")

        response = await call_next(request)
        return response

    def _unauthorized_response(self, detail: str) -> JSONResponse:
        """Создает стандартный ответ 401."""
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": detail, "code": "UNAUTHORIZED"},
            headers={"WWW-Authenticate": "Bearer"},
        )

from fastapi import Request, HTTPException, status

def get_current_user_id(request: Request) -> int:
    """
    Извлекает проверенный user_id, сохраненный AuthMiddleware 
    в объекте request.state. (Используется в роутах через Depends)
    """
    user_id = getattr(request.state, "user_id", None)
    
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="User ID not found in request state. Authentication check failed."
        )
        
    return int(user_id)