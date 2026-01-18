from typing import Optional

from pydantic import BaseModel, ConfigDict

class students01(BaseModel):
    std_no: int | None = None
    std_name: Optional[str] = None
    std_age: int | None = None
    model_config = ConfigDict(from_attributes=True)
class material01(BaseModel):
    mtl_no: int | None = None
    mtl_name: Optional[str] = None
    mtl_std_no: int | None = None
    mtl_std_mark: int | None = None
