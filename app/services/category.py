from sqlalchemy.orm import Session
from app.repositories.category import category_repo
from app.schemas.category import CategoryCreate, CategoryUpdate
from app.core.exceptions import BadRequestException, NotFoundException
from app.models.category import Category

class CategoryService:
    @staticmethod
    def create_category(db: Session, category_in: CategoryCreate) -> Category:
        existing = category_repo.get_by_name(db, name=category_in.name)
        if existing:
            raise BadRequestException("Category with this name already exists")
        if category_in.parent_id:
            parent = category_repo.get(db, id=category_in.parent_id)
            if not parent:
                raise BadRequestException("Parent category not found")
        return category_repo.create(db, obj_in=category_in)

    @staticmethod
    def get_category(db: Session, category_id: int) -> Category:
        category = category_repo.get(db, id=category_id)
        if not category:
            raise NotFoundException("Category not found")
        return category

    @staticmethod
    def update_category(db: Session, category_id: int, category_in: CategoryUpdate) -> Category:
        category = CategoryService.get_category(db, category_id)
        if category_in.name:
            existing = category_repo.get_by_name(db, name=category_in.name)
            if existing and existing.id != category_id:
                raise BadRequestException("Category with this name already exists")
        if category_in.parent_id:
            parent = category_repo.get(db, id=category_in.parent_id)
            if not parent:
                raise BadRequestException("Parent category not found")
        return category_repo.update(db, db_obj=category, obj_in=category_in)

    @staticmethod
    def delete_category(db: Session, category_id: int) -> Category:
        category = CategoryService.get_category(db, category_id)
        return category_repo.remove(db, id=category.id)

category_service = CategoryService()
