from pydantic import BaseModel, Field


class FeatureDriftResult(BaseModel):
    feature: str = Field(min_length=1)
    psi: float = Field(ge=0.0)
    status: str = Field(pattern="^(ok|warn|alert)$")


class DriftReport(BaseModel):
    features: list[FeatureDriftResult]
    max_psi: float = Field(ge=0.0)
    alerts: int = Field(ge=0)
