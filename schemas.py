from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Patients(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadPatients(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Providers(BaseModel):
    user_id: Optional[int]=None
    specialization: Optional[str]=None
    license_number: Optional[str]=None
    department_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProviders(BaseModel):
    user_id: Optional[int]=None
    specialization: Optional[str]=None
    license_number: Optional[str]=None
    department_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAppointments(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ClinicalEntries(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    entry_type: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadClinicalEntries(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    entry_type: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: int = Field(...)
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostClinicalEntries(BaseModel):
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    entry_type: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutClinicalEntriesId(BaseModel):
    id: int = Field(...)
    patient_id: Optional[int]=None
    provider_id: Optional[int]=None
    entry_type: Optional[str]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPatients(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviders(BaseModel):
    user_id: Optional[int]=None
    specialization: Optional[str]=None
    license_number: Optional[str]=None
    department_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPatientsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    specialization: Optional[str]=None
    license_number: Optional[str]=None
    department_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProvidersIdQueryParams(BaseModel):
    """Query parameter validation for get_providers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClinicalEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_clinical_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClinicalEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_clinical_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProvidersIdQueryParams(BaseModel):
    """Query parameter validation for delete_providers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePatientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPatientsIdQueryParams(BaseModel):
    """Query parameter validation for get_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
