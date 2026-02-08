from fastapi import APIRouter, Depends
from ..auth import get_current_user
from ..schemas import UserResponse

router = APIRouter()

@router.get("/auth/me")
async def get_current_user_info(current_user: dict = Depends(get_current_user)) -> UserResponse:
    """
    Get current user info from JWT token.

    Args:
        current_user: Current user info from JWT token

    Returns:
        UserResponse: User information
    """
    return UserResponse(
        id=current_user["user_id"],
        email=current_user.get("email", ""),
        name=None  # Name would come from database lookup in a real implementation
    )