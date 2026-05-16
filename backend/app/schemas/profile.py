"""
Backward-compatible re-exports.
All schema logic lives in profile_schema.py.
"""
from app.schemas.profile_schema import (
    CreateProfileRequest,
    UpdateProfileRequest,
    ProfileResponse,
)

# Legacy aliases used internally by service + routes
ProfileCreate = CreateProfileRequest
ProfileUpdate = UpdateProfileRequest

__all__ = [
    "CreateProfileRequest",
    "UpdateProfileRequest",
    "ProfileResponse",
    "ProfileCreate",
    "ProfileUpdate",
]
