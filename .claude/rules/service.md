---
paths:
  - "app/**/service.py"
  - "app/**/schemas.py"
---
# Service layer conventions

- Business rules belong in the service layer only (not router, not repository).
- DTOs are Pydantic models in `schemas.py`; response models use
  `model_config = ConfigDict(from_attributes=True)` and `.model_validate(entity)`.
