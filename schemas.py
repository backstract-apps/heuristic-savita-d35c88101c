from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[Any]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    cost: Optional[float]=None


class ReadItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    type: Optional[str]=None
    start_time_dt: Optional[Any]=None
    cost: Optional[float]=None
    class Config:
        from_attributes = True


class Collaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None


class ReadCollaborators(BaseModel):
    trip_id: int
    user_id: int
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDocuments(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItineraryItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    type: Optional[str]=None
    start_time_dt: Optional[str]=None
    cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostItineraryItems(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    type: Optional[str]=None
    start_time_dt: Optional[str]=None
    cost: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCollaborators(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_date_dt: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollaboratorsTripId(BaseModel):
    trip_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollaboratorsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_collaborators_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteItineraryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_itinerary_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
