from dataclasses import dataclass


@dataclass(frozen=True)
class HashedPassword:
    value: str
    