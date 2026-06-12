from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models.role import Role
from app.models.user import User
from app.core.security import get_password_hash

def seed_db():
    db: Session = SessionLocal()

    # Create Roles
    roles = ["Super Admin", "Vendor", "Customer"]
    for role_name in roles:
        existing_role = db.query(Role).filter(Role.name == role_name).first()
        if not existing_role:
            role = Role(name=role_name)
            db.add(role)
    db.commit()

    # Create Super Admin User
    admin_role = db.query(Role).filter(Role.name == "Super Admin").first()
    if admin_role:
        existing_admin = db.query(User).filter(User.email == "admin@example.com").first()
        if not existing_admin:
            admin_user = User(
                email="admin@example.com",
                hashed_password=get_password_hash("admin123"),
                role_id=admin_role.id,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("Super Admin created successfully. (Email: admin@example.com, Password: admin123)")

    db.close()

if __name__ == "__main__":
    seed_db()
    print("Database seeded successfully.")
