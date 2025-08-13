from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None


class ReadParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None


class ReadVehicles(BaseModel):
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None


class ReadParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingEventsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True

