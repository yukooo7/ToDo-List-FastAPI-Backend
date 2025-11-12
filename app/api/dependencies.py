from fastapi import Request, HTTPException, status
from typing import Optional

def get_current_user_id(request: Request) -> int:
    """
    Извлекает проверенный user_id, который был сохранен AuthMiddleware 
    в объекте request.state.
    
    Эта функция-зависимость используется в роутах через Depends().
    """
    user_id: Optional[int] = getattr(request.state, "user_id", None)
    
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Требуется аутентификация. ID пользователя не найден в запросе."
        )
        
    return user_id