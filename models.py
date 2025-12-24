from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Patients(Base):
    __tablename__ = 'patients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    date_of_birth_dt = Column(Date, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Providers(Base):
    __tablename__ = 'providers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    specialization = Column(String, primary_key=False )
    license_number = Column(String, primary_key=False )
    department_name = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Appointments(Base):
    __tablename__ = 'appointments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    patient_id = Column(Integer, primary_key=False )
    provider_id = Column(Integer, primary_key=False )
    appointment_date_dt = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ClinicalEntries(Base):
    __tablename__ = 'clinical_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    patient_id = Column(Integer, primary_key=False )
    provider_id = Column(Integer, primary_key=False )
    entry_type = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


