from app.features.categories.repository import category_repository
from app.features.products.model import Product
from app.features.products.repository import product_repository
from app.integrations.cloudinary.service import cloudinary_service


class ProductService:
    def list_products(self, user_id: int) -> list[Product]:
        return product_repository.list_by_user(user_id)

    def get_product(self, product_id: int, user_id: int) -> Product:
        product = product_repository.find_by_id_and_user(product_id, user_id)

        if product is None:
            raise ValueError("Producto no encontrado.")

        return product

    def create_product(self, data, user_id: int) -> Product:
        category = category_repository.find_by_id_and_user(data.category_id, user_id)

        if category is None:
            raise ValueError("La categoría no existe o no pertenece al usuario.")

        existing_product = product_repository.find_by_sku_and_user(data.sku, user_id)

        if existing_product is not None:
            raise ValueError("Ya existe un producto con ese SKU.")

        product = Product(
            user_id=user_id,
            category_id=data.category_id,
            name=data.name,
            description=data.description,
            sku=data.sku,
            barcode=data.barcode,
            sale_price=data.sale_price,
            current_stock=data.current_stock,
            min_stock=data.min_stock,
            image_url=data.image_url,
            image_public_id=data.image_public_id,
        )

        return product_repository.save(product)

    def update_product(self, product_id: int, data, user_id: int) -> Product:
        product = self.get_product(product_id, user_id)

        category = category_repository.find_by_id_and_user(data.category_id, user_id)

        if category is None:
            raise ValueError("La categoría no existe o no pertenece al usuario.")

        existing_product = product_repository.find_by_sku_and_user(data.sku, user_id)

        if existing_product is not None and existing_product.id != product.id:
            raise ValueError("Ya existe un producto con ese SKU.")

        product.category_id = data.category_id
        product.name = data.name
        product.description = data.description
        product.sku = data.sku
        product.barcode = data.barcode
        product.sale_price = data.sale_price
        product.min_stock = data.min_stock
        product.image_url = data.image_url
        product.image_public_id = data.image_public_id

        product_repository.commit()
        return product

    def delete_product(self, product_id: int, user_id: int) -> Product:
        product = self.get_product(product_id, user_id)
        product.is_active = False
        product_repository.commit()
        return product

    def serialize_product(self, product: Product) -> dict:
        return {
            "id": product.id,
            "user_id": product.user_id,
            "category_id": product.category_id,
            "name": product.name,
            "description": product.description,
            "sku": product.sku,
            "barcode": product.barcode,
            "image_url": product.image_url,
            "image_public_id": product.image_public_id,
            "sale_price": str(product.sale_price),
            "current_stock": product.current_stock,
            "min_stock": product.min_stock,
            "is_active": product.is_active,
            "created_at": product.created_at.isoformat() if product.created_at else None,
            "updated_at": product.updated_at.isoformat() if product.updated_at else None,
        }
        
    def upload_product_image(self, product_id: int, image_file, user_id: int) -> Product:
        product = self.get_product(product_id, user_id)

        uploaded_image = cloudinary_service.upload_image(
            image_file=image_file,
            folder=f"inventory/users/{user_id}/products"
        )

        product.image_url = uploaded_image["image_url"]
        product.image_public_id = uploaded_image["image_public_id"]

        product_repository.commit()

        return product


product_service = ProductService()