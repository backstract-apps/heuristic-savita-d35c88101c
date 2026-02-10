from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_trips(request: Request, db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_itinerary_items(request: Request, db: Session):

    query = db.query(models.ItineraryItems)

    itinerary_items_all = query.all()
    itinerary_items_all = (
        [new_data.to_dict() for new_data in itinerary_items_all]
        if itinerary_items_all
        else itinerary_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_all": itinerary_items_all},
    }
    return res


async def put_itinerary_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItineraryItemsId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    type: str = raw_data.type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    cost: float = raw_data.cost

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))
    itinerary_items_edited_record = query.first()

    if itinerary_items_edited_record:
        for key, value in {
            "id": id,
            "cost": cost,
            "type": type,
            "title": title,
            "trip_id": trip_id,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(itinerary_items_edited_record, key, value)

        db.commit()

        # db.refresh(itinerary_items_edited_record)

        itinerary_items_edited_record = (
            itinerary_items_edited_record.to_dict()
            if hasattr(itinerary_items_edited_record, "to_dict")
            else vars(itinerary_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_edited_record": itinerary_items_edited_record},
    }
    return res


async def get_documents(request: Request, db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_collaborators(request: Request, db: Session):

    query = db.query(models.Collaborators)

    collaborators_all = query.all()
    collaborators_all = (
        [new_data.to_dict() for new_data in collaborators_all]
        if collaborators_all
        else collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_all": collaborators_all},
    }
    return res


async def get_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def get_itinerary_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    itinerary_items_one = query.first()

    itinerary_items_one = (
        (
            itinerary_items_one.to_dict()
            if hasattr(itinerary_items_one, "to_dict")
            else vars(itinerary_items_one)
        )
        if itinerary_items_one
        else itinerary_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_one": itinerary_items_one},
    }
    return res


async def get_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))

    collaborators_one = query.first()

    collaborators_one = (
        (
            collaborators_one.to_dict()
            if hasattr(collaborators_one, "to_dict")
            else vars(collaborators_one)
        )
        if collaborators_one
        else collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_one": collaborators_one},
    }
    return res


async def post_trips(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrips,
):
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "currency": currency,
        "owner_id": owner_id,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def post_documents(
    request: Request,
    db: Session,
    raw_data: schemas.PostDocuments,
):
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "trip_id": trip_id,
        "file_url": file_url,
        "created_at_dt": created_at_dt,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    # db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def post_itinerary_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostItineraryItems,
):
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    type: str = raw_data.type
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    cost: float = raw_data.cost

    record_to_be_added = {
        "cost": cost,
        "type": type,
        "title": title,
        "trip_id": trip_id,
        "start_time_dt": start_time_dt,
    }
    new_itinerary_items = models.ItineraryItems(**record_to_be_added)
    db.add(new_itinerary_items)
    db.commit()
    # db.refresh(new_itinerary_items)
    itinerary_items_inserted_record = new_itinerary_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_inserted_record": itinerary_items_inserted_record},
    }
    return res


async def post_collaborators(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollaborators,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role

    record_to_be_added = {"role": role, "trip_id": trip_id, "user_id": user_id}
    new_collaborators = models.Collaborators(**record_to_be_added)
    db.add(new_collaborators)
    db.commit()
    # db.refresh(new_collaborators)
    collaborators_inserted_record = new_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_inserted_record": collaborators_inserted_record},
    }
    return res


async def put_trips_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripsId,
):
    id: Union[int, float] = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "currency": currency,
            "owner_id": owner_id,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def put_documents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDocumentsId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    title: str = raw_data.title
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "trip_id": trip_id,
            "file_url": file_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()

        # db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def put_collaborators_trip_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollaboratorsTripId,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))
    collaborators_edited_record = query.first()

    if collaborators_edited_record:
        for key, value in {
            "role": role,
            "trip_id": trip_id,
            "user_id": user_id,
        }.items():
            setattr(collaborators_edited_record, key, value)

        db.commit()

        # db.refresh(collaborators_edited_record)

        collaborators_edited_record = (
            collaborators_edited_record.to_dict()
            if hasattr(collaborators_edited_record, "to_dict")
            else vars(collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_edited_record": collaborators_edited_record},
    }
    return res


async def delete_documents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_collaborators_trip_id(
    request: Request, db: Session, trip_id: Union[int, float]
):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.trip_id == trip_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collaborators_deleted = record_to_delete.to_dict()
    else:
        collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_deleted": collaborators_deleted},
    }
    return res


async def delete_itinerary_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ItineraryItems)
    query = query.filter(and_(models.ItineraryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        itinerary_items_deleted = record_to_delete.to_dict()
    else:
        itinerary_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"itinerary_items_deleted": itinerary_items_deleted},
    }
    return res
