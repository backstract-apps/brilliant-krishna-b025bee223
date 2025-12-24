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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_providers_id(db: Session, id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))

    providers_one = query.first()

    providers_one = (
        (
            providers_one.to_dict()
            if hasattr(providers_one, "to_dict")
            else vars(providers_one)
        )
        if providers_one
        else providers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_one": providers_one},
    }
    return res


async def get_patients(db: Session):

    query = db.query(models.Patients)

    patients_all = query.all()
    patients_all = (
        [new_data.to_dict() for new_data in patients_all]
        if patients_all
        else patients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_all": patients_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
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


async def get_providers(db: Session):

    query = db.query(models.Providers)

    providers_all = query.all()
    providers_all = (
        [new_data.to_dict() for new_data in providers_all]
        if providers_all
        else providers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_all": providers_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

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


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    patient_id: int = raw_data.patient_id
    provider_id: int = raw_data.provider_id
    appointment_date_dt: str = convert_to_datetime(raw_data.appointment_date_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "patient_id": patient_id,
        "provider_id": provider_id,
        "created_at_dt": created_at_dt,
        "appointment_date_dt": appointment_date_dt,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    # db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    patient_id: int = raw_data.patient_id
    provider_id: int = raw_data.provider_id
    appointment_date_dt: str = convert_to_datetime(raw_data.appointment_date_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "patient_id": patient_id,
            "provider_id": provider_id,
            "created_at_dt": created_at_dt,
            "appointment_date_dt": appointment_date_dt,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()

        # db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_clinical_entries_id(db: Session, id: int):

    query = db.query(models.ClinicalEntries)
    query = query.filter(and_(models.ClinicalEntries.id == id))

    clinical_entries_one = query.first()

    clinical_entries_one = (
        (
            clinical_entries_one.to_dict()
            if hasattr(clinical_entries_one, "to_dict")
            else vars(clinical_entries_one)
        )
        if clinical_entries_one
        else clinical_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_entries_one": clinical_entries_one},
    }
    return res


async def post_clinical_entries(db: Session, raw_data: schemas.PostClinicalEntries):
    patient_id: int = raw_data.patient_id
    provider_id: int = raw_data.provider_id
    entry_type: str = raw_data.entry_type
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "entry_type": entry_type,
        "patient_id": patient_id,
        "provider_id": provider_id,
        "created_at_dt": created_at_dt,
    }
    new_clinical_entries = models.ClinicalEntries(**record_to_be_added)
    db.add(new_clinical_entries)
    db.commit()
    # db.refresh(new_clinical_entries)
    clinical_entries_inserted_record = new_clinical_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_entries_inserted_record": clinical_entries_inserted_record},
    }
    return res


async def put_clinical_entries_id(db: Session, raw_data: schemas.PutClinicalEntriesId):
    id: int = raw_data.id
    patient_id: int = raw_data.patient_id
    provider_id: int = raw_data.provider_id
    entry_type: str = raw_data.entry_type
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ClinicalEntries)
    query = query.filter(and_(models.ClinicalEntries.id == id))
    clinical_entries_edited_record = query.first()

    if clinical_entries_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "entry_type": entry_type,
            "patient_id": patient_id,
            "provider_id": provider_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(clinical_entries_edited_record, key, value)

        db.commit()

        # db.refresh(clinical_entries_edited_record)

        clinical_entries_edited_record = (
            clinical_entries_edited_record.to_dict()
            if hasattr(clinical_entries_edited_record, "to_dict")
            else vars(clinical_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_entries_edited_record": clinical_entries_edited_record},
    }
    return res


async def delete_clinical_entries_id(db: Session, id: int):

    query = db.query(models.ClinicalEntries)
    query = query.filter(and_(models.ClinicalEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clinical_entries_deleted = record_to_delete.to_dict()
    else:
        clinical_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_entries_deleted": clinical_entries_deleted},
    }
    return res


async def post_patients(db: Session, raw_data: schemas.PostPatients):
    user_id: int = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth_dt: datetime.date = convert_to_datetime(raw_data.date_of_birth_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "last_name": last_name,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "date_of_birth_dt": date_of_birth_dt,
    }
    new_patients = models.Patients(**record_to_be_added)
    db.add(new_patients)
    db.commit()
    # db.refresh(new_patients)
    patients_inserted_record = new_patients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_inserted_record": patients_inserted_record},
    }
    return res


async def get_users(db: Session):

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


async def post_providers(db: Session, raw_data: schemas.PostProviders):
    user_id: int = raw_data.user_id
    specialization: str = raw_data.specialization
    license_number: str = raw_data.license_number
    department_name: str = raw_data.department_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "license_number": license_number,
        "specialization": specialization,
        "department_name": department_name,
    }
    new_providers = models.Providers(**record_to_be_added)
    db.add(new_providers)
    db.commit()
    # db.refresh(new_providers)
    providers_inserted_record = new_providers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_inserted_record": providers_inserted_record},
    }
    return res


async def delete_providers_id(db: Session, id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        providers_deleted = record_to_delete.to_dict()
    else:
        providers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_deleted": providers_deleted},
    }
    return res


async def put_patients_id(db: Session, raw_data: schemas.PutPatientsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth_dt: datetime.date = convert_to_datetime(raw_data.date_of_birth_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))
    patients_edited_record = query.first()

    if patients_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_name": last_name,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "date_of_birth_dt": date_of_birth_dt,
        }.items():
            setattr(patients_edited_record, key, value)

        db.commit()

        # db.refresh(patients_edited_record)

        patients_edited_record = (
            patients_edited_record.to_dict()
            if hasattr(patients_edited_record, "to_dict")
            else vars(patients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_edited_record": patients_edited_record},
    }
    return res


async def delete_patients_id(db: Session, id: int):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        patients_deleted = record_to_delete.to_dict()
    else:
        patients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_deleted": patients_deleted},
    }
    return res


async def get_clinical_entries(db: Session):

    query = db.query(models.ClinicalEntries)

    clinical_entries_all = query.all()
    clinical_entries_all = (
        [new_data.to_dict() for new_data in clinical_entries_all]
        if clinical_entries_all
        else clinical_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_entries_all": clinical_entries_all},
    }
    return res


async def put_providers_id(db: Session, raw_data: schemas.PutProvidersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    specialization: str = raw_data.specialization
    license_number: str = raw_data.license_number
    department_name: str = raw_data.department_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))
    providers_edited_record = query.first()

    if providers_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "license_number": license_number,
            "specialization": specialization,
            "department_name": department_name,
        }.items():
            setattr(providers_edited_record, key, value)

        db.commit()

        # db.refresh(providers_edited_record)

        providers_edited_record = (
            providers_edited_record.to_dict()
            if hasattr(providers_edited_record, "to_dict")
            else vars(providers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_edited_record": providers_edited_record},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_users_id(db: Session, id: int):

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


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def get_patients_id(db: Session, id: int):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    patients_one = query.first()

    patients_one = (
        (
            patients_one.to_dict()
            if hasattr(patients_one, "to_dict")
            else vars(patients_one)
        )
        if patients_one
        else patients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_one": patients_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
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
