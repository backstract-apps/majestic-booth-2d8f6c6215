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
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"id": id, "name": name, "email": email}.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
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


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_mayson_request_logger(request: Request, db: Session):

    query = db.query(models.MaysonRequestLogger)

    mayson_request_logger_all = query.all()
    mayson_request_logger_all = (
        [new_data.to_dict() for new_data in mayson_request_logger_all]
        if mayson_request_logger_all
        else mayson_request_logger_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_all": mayson_request_logger_all},
    }
    return res


async def get_items_sold(request: Request, db: Session):

    query = db.query(models.ItemsSold)

    items_sold_all = query.all()
    items_sold_all = (
        [new_data.to_dict() for new_data in items_sold_all]
        if items_sold_all
        else items_sold_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_all": items_sold_all},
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


async def get_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    mayson_request_logger_one = query.first()

    mayson_request_logger_one = (
        (
            mayson_request_logger_one.to_dict()
            if hasattr(mayson_request_logger_one, "to_dict")
            else vars(mayson_request_logger_one)
        )
        if mayson_request_logger_one
        else mayson_request_logger_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_one": mayson_request_logger_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email

    record_to_be_added = {"name": name, "email": email}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    price: str = raw_data.price

    record_to_be_added = {"name": name, "price": price}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def get_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    items_sold_one = query.first()

    items_sold_one = (
        (
            items_sold_one.to_dict()
            if hasattr(items_sold_one, "to_dict")
            else vars(items_sold_one)
        )
        if items_sold_one
        else items_sold_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_one": items_sold_one},
    }
    return res


async def post_mayson_request_logger(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonRequestLogger,
):
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    record_to_be_added = {
        "path": path,
        "style": style,
        "method": method,
        "ts_utc": ts_utc,
        "message": message,
        "client_ip": client_ip,
        "user_agent": user_agent,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "query_params": query_params,
        "content_length": content_length,
    }
    new_mayson_request_logger = models.MaysonRequestLogger(**record_to_be_added)
    db.add(new_mayson_request_logger)
    db.commit()
    db.refresh(new_mayson_request_logger)
    mayson_request_logger_inserted_record = new_mayson_request_logger.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_inserted_record": mayson_request_logger_inserted_record
        },
    }
    return res


async def post_items_sold(
    request: Request,
    db: Session,
    raw_data: schemas.PostItemsSold,
):
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    record_to_be_added = {
        "price": price,
        "quantity": quantity,
        "price_per_item": price_per_item,
    }
    new_items_sold = models.ItemsSold(**record_to_be_added)
    db.add(new_items_sold)
    db.commit()
    db.refresh(new_items_sold)
    items_sold_inserted_record = new_items_sold.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_inserted_record": items_sold_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    price: str = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {"id": id, "name": name, "price": price}.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def put_mayson_request_logger_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonRequestLoggerId,
):
    id: Union[int, float] = raw_data.id
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))
    mayson_request_logger_edited_record = query.first()

    if mayson_request_logger_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "style": style,
            "method": method,
            "ts_utc": ts_utc,
            "message": message,
            "client_ip": client_ip,
            "user_agent": user_agent,
            "duration_ms": duration_ms,
            "status_code": status_code,
            "query_params": query_params,
            "content_length": content_length,
        }.items():
            setattr(mayson_request_logger_edited_record, key, value)

        db.commit()

        db.refresh(mayson_request_logger_edited_record)

        mayson_request_logger_edited_record = (
            mayson_request_logger_edited_record.to_dict()
            if hasattr(mayson_request_logger_edited_record, "to_dict")
            else vars(mayson_request_logger_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_edited_record": mayson_request_logger_edited_record
        },
    }
    return res


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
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


async def put_items_sold_item_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemsSoldItemId,
):
    item_id: Union[int, float] = raw_data.item_id
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))
    items_sold_edited_record = query.first()

    if items_sold_edited_record:
        for key, value in {
            "price": price,
            "item_id": item_id,
            "quantity": quantity,
            "price_per_item": price_per_item,
        }.items():
            setattr(items_sold_edited_record, key, value)

        db.commit()

        db.refresh(items_sold_edited_record)

        items_sold_edited_record = (
            items_sold_edited_record.to_dict()
            if hasattr(items_sold_edited_record, "to_dict")
            else vars(items_sold_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_edited_record": items_sold_edited_record},
    }
    return res


async def delete_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_request_logger_deleted = record_to_delete.to_dict()
    else:
        mayson_request_logger_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_deleted": mayson_request_logger_deleted},
    }
    return res


async def delete_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        items_sold_deleted = record_to_delete.to_dict()
    else:
        items_sold_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_deleted": items_sold_deleted},
    }
    return res
