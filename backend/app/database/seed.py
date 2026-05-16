import logging
from sqlalchemy.orm import Session
from app.models.user import User, UserRole
from app.services.auth_service import hash_password

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
if not logger.handlers:
    ch = logging.StreamHandler()
    logger.addHandler(ch)

def seed_database(db: Session):
    # Check if we have any users
    if db.query(User).first() is None:
        logger.info("Database is empty, creating default users...")
        
        officer = User(
            full_name="System Admin",
            email="admin@safemedai.com",
            hashed_password=hash_password("admin123"),
            role=UserRole.officer,
            is_verified=True,
        )
        
        doctor = User(
            full_name="Dr. Default",
            email="doctor@safemedai.com",
            hashed_password=hash_password("doctor123"),
            role=UserRole.doctor,
            is_verified=True,
            license_number="SYS123"
        )
        
        db.add(officer)
        db.add(doctor)
        db.commit()
        logger.info("Default users created successfully.")
        logger.info("Admin: admin@safemedai.com / admin123")
        logger.info("Doctor: doctor@safemedai.com / doctor123")
