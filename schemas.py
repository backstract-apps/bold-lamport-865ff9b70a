from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Categories(BaseModel):
    name: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    icon: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: float


class ReadOrderItems(BaseModel):
    order_id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_name: str
    customer_phone: str
    customer_address: str
    total_price: float
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    customer_name: str
    customer_phone: str
    customer_address: str
    total_price: float
    status: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: int
    created_at_dt: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    category_id: int
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    stock: int
    is_featured: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    category_id: int
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    stock: int
    is_featured: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StoreProfile(BaseModel):
    store_name: str
    tagline: Optional[str]=None
    description: Optional[str]=None
    whatsapp_number: str
    address: Optional[str]=None
    logo_url: Optional[str]=None
    instagram_url: Optional[str]=None
    facebook_url: Optional[str]=None
    tiktok_url: Optional[str]=None
    operating_hours: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadStoreProfile(BaseModel):
    store_name: str
    tagline: Optional[str]=None
    description: Optional[str]=None
    whatsapp_number: str
    address: Optional[str]=None
    logo_url: Optional[str]=None
    instagram_url: Optional[str]=None
    facebook_url: Optional[str]=None
    tiktok_url: Optional[str]=None
    operating_hours: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Testimonials(BaseModel):
    customer_name: str
    rating: int
    review: str
    product_id: Optional[Union[int, float]]=None
    is_visible: int
    created_at_dt: Optional[Any]=None


class ReadTestimonials(BaseModel):
    customer_name: str
    rating: int
    review: str
    product_id: Optional[Union[int, float]]=None
    is_visible: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductImages(BaseModel):
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=100)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=100)
    sort_order: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    product_name: str = Field(..., max_length=255)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    product_name: str = Field(..., max_length=255)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    icon: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    category_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    stock: Union[int, float] = Field(...)
    is_featured: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    category_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    stock: Union[int, float] = Field(...)
    is_featured: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStoreProfile(BaseModel):
    store_name: str = Field(..., max_length=255)
    tagline: Optional[str]=None
    description: Optional[str]=None
    whatsapp_number: str = Field(..., max_length=20)
    address: Optional[str]=None
    logo_url: Optional[str]=None
    instagram_url: Optional[str]=None
    facebook_url: Optional[str]=None
    tiktok_url: Optional[str]=None
    operating_hours: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStoreProfileId(BaseModel):
    id: str = Field(..., max_length=100)
    store_name: str = Field(..., max_length=255)
    tagline: Optional[str]=None
    description: Optional[str]=None
    whatsapp_number: str = Field(..., max_length=20)
    address: Optional[str]=None
    logo_url: Optional[str]=None
    instagram_url: Optional[str]=None
    facebook_url: Optional[str]=None
    tiktok_url: Optional[str]=None
    operating_hours: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTestimonials(BaseModel):
    customer_name: str = Field(..., max_length=150)
    rating: Union[int, float] = Field(...)
    review: str = Field(..., max_length=100)
    product_id: Optional[Union[int, float]]=None
    is_visible: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTestimonialsId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_name: str = Field(..., max_length=150)
    rating: Union[int, float] = Field(...)
    review: str = Field(..., max_length=100)
    product_id: Optional[Union[int, float]]=None
    is_visible: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_name: str = Field(..., max_length=150)
    customer_phone: str = Field(..., max_length=20)
    customer_address: str = Field(..., max_length=100)
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    customer_name: str = Field(..., max_length=150)
    customer_phone: str = Field(..., max_length=20)
    customer_address: str = Field(..., max_length=100)
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStoreProfileIdQueryParams(BaseModel):
    """Query parameter validation for get_store_profile_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for get_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTestimonialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_testimonials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStoreProfileIdQueryParams(BaseModel):
    """Query parameter validation for delete_store_profile_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
