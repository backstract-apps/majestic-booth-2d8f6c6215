from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: str
    price: Any


class ReadProducts(BaseModel):
    name: str
    price: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: str
    email: str


class ReadUsers(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True


class ItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None


class ReadItemsSold(BaseModel):
    quantity: int
    price_per_item: int
    price: Optional[float]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: str = Field(..., max_length=100)
    price: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMaysonRequestLogger(BaseModel):
    ts_utc: Any = Field(...)
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None

    class Config:
        from_attributes = True



class PostItemsSold(BaseModel):
    quantity: Union[int, float] = Field(...)
    price_per_item: Union[int, float] = Field(...)
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    price: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutMaysonRequestLoggerId(BaseModel):
    id: Union[int, float] = Field(...)
    ts_utc: Any = Field(...)
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None

    class Config:
        from_attributes = True



class PutItemsSoldItemId(BaseModel):
    item_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    price_per_item: Union[int, float] = Field(...)
    price: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for get_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItemsSoldItemIdQueryParams(BaseModel):
    """Query parameter validation for get_items_sold_item_id"""
    item_id: int = Field(..., ge=1, description="Item Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for delete_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemsSoldItemIdQueryParams(BaseModel):
    """Query parameter validation for delete_items_sold_item_id"""
    item_id: int = Field(..., ge=1, description="Item Id")

    class Config:
        populate_by_name = True
