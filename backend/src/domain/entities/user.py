from dataclasses import dataclass


@dataclass(slots=True)
class User:
    id: str
    email: str
    hashed_password: str
    role: str
    is_active: bool = True
