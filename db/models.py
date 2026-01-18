# from sqlalchemy import Column, String, DateTime, Boolean, ARRAY, Index, Integer, Enum, \
#     JSON, Interval, BigInteger, Float
# from sqlalchemy.ext.mutable import MutableList
# from sqlalchemy.sql import func
# from datetime import datetime
# from sqlalchemy.orm import validates
#
from sqlalchemy import Index, Column, String, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from db import utils

try:
    from sqlalchemy.orm import declarative_base, validates
except ImportError:
    from sqlalchemy.ext.declarative import declarative_base
#
# from models import utils
#
BASE = declarative_base(cls=utils.Model)
SCHEMA = 'jaf'  # Define schema name for all tables


class students01(BASE):
    """
    Represents the input data for data quality checks.
    Stores metadata about the data source, processing options, and validation settings.
    """

    __tablename__ = 'std'  # Single table for both Feed and BlazeFeed
    __table_args__ = (
        Index(
            'idx_std_01',
            'std_no',
        ),
        {'extend_existing': True, 'schema': SCHEMA},
    )

    std_no = Column(BigInteger, primary_key=True)  # Discriminator column to differentiate subclasses

    std_name = Column(String)
    std_age = Column(BigInteger)


    @validates('name', )
    def convert_to_upper(self, key, value):
        """Ensure the field is always uppercase."""
        return value.upper()


    def __str__(self):
        return f"{self.schema}.{self.name}"

    def __eq__(self, other):
        # assert isinstance(other, Feed), "Can Only Compare Feed to Feed, no other object is allowed"
        if isinstance(other, str):
            schema, name = other.split('.')
            return self.schema == schema and self.name == name
        elif isinstance(other, Feed):
            return self.schema == other.schema and self.name == other.name
        else:
            raise TypeError("Can compare students only to students or String[Schema.Name]")

class material01(BASE):
    """
    Represents the input data for data quality checks.
    Stores metadata about the data source, processing options, and validation settings.
    """

    __tablename__ = 'material'  # Single table for both Feed and BlazeFeed
    __table_args__ = (
        Index(
            'idx_mtl_01',
            'mtl_no',
        ),
        {'extend_existing': True, 'schema': SCHEMA},
    )

    mtl_no = Column(BigInteger, primary_key=True)  # Discriminator column to differentiate subclasses

    mtl_name = Column(String)
    mtl_std_no = Column(
        BigInteger,
        ForeignKey("jaf.std.std_no", ondelete="CASCADE"),
        nullable=False
    )
    mtl_std_mark = Column(BigInteger, primary_key=True)
    student = relationship("students01", backref="material01")

    @validates('name', )
    def convert_to_upper(self, key, value):
        """Ensure the field is always uppercase."""
        return value.upper()


    def __str__(self):
        return f"{self.schema}.{self.name}"

    def __eq__(self, other):
        # assert isinstance(other, Feed), "Can Only Compare Feed to Feed, no other object is allowed"
        if isinstance(other, str):
            schema, name = other.split('.')
            return self.schema == schema and self.name == name
        elif isinstance(other, Feed):
            return self.schema == other.schema and self.name == other.name
        else:
            raise TypeError("Can compare students only to students or String[Schema.Name]")