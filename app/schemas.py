"""
Pydantic schemas for request/response validation.

TODO: Complete the schema definitions below.
"""

from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional


# =============================================================================
# TODO 1: Define PredictionRequest schema
# =============================================================================
# Requirements:
# - user_id: string, required, example "196"
# - movie_id: string, required, example "242"
#
# Hint: Use Field(..., example="value") for required fields with examples

class PredictionRequest(BaseModel):
    """Request schema for prediction endpoint."""

    user_id: str = Field(..., description="User ID", examples=["196"])
    movie_id: str = Field(..., description="Movie ID", examples=["242"])

    model_config = ConfigDict(
        json_schema_extra={"example": {"user_id": "196", "movie_id": "242"}}
    )


# =============================================================================
# TODO 2: Define PredictionResponse schema
# =============================================================================
# Requirements:
# - user_id: string
# - movie_id: string
# - predicted_rating: float (the predicted rating 1.0-5.0)
# - model_version: string

class PredictionResponse(BaseModel):
    """Response schema for prediction endpoint."""

    user_id: str = Field(..., description="User ID", examples=["196"])
    movie_id: str = Field(..., description="Movie ID", examples=["242"])
    predicted_rating: float = Field(
        ..., description="Predicted rating (1.0-5.0)", examples=[3.87]
    )
    model_version: str = Field(..., description="Model version", examples=["1.0.0"])

    # `model_version` starts with "model_"; opt out of pydantic's protected
    # namespace so no spurious warning is emitted.
    model_config = ConfigDict(protected_namespaces=())


# =============================================================================
# TODO 3: Define HealthResponse schema
# =============================================================================
# Requirements:
# - status: string (e.g., "healthy", "unhealthy")
# - model_loaded: boolean

class HealthResponse(BaseModel):
    """Response schema for health check endpoint."""

    status: str = Field(..., description="Service status", examples=["healthy"])
    model_loaded: bool = Field(
        ..., description="Whether the model is loaded", examples=[True]
    )

    model_config = ConfigDict(protected_namespaces=())


# =============================================================================
# BONUS: Define BatchPredictionRequest and BatchPredictionResponse
# =============================================================================
# For batch predictions (optional)

class PredictionItem(BaseModel):
    """Single prediction item for batch requests."""
    user_id: str
    movie_id: str


class BatchPredictionRequest(BaseModel):
    """Request schema for batch prediction endpoint."""
    predictions: List[PredictionItem]


class BatchPredictionResponse(BaseModel):
    """Response schema for batch prediction endpoint."""
    predictions: List[PredictionResponse]
    total_count: int
