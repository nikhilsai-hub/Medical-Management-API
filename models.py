from sqlalchemy import Column, Integer, String, Date
from database import Base

class Patient(Base):
    __tablename__ = "patients"

    patient_id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String(100))
    age = Column(Integer)
    gender = Column(String(20))
    disease = Column(String(100))
    doctor_name = Column(String(100))
    admission_date = Column(Date)
    phone_number = Column(String(15))