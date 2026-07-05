import cloudinary
import cloudinary.uploader

from app.config import Config


cloudinary.config(
    cloud_name=Config.CLOUDINARY_CLOUD_NAME,
    api_key=Config.CLOUDINARY_API_KEY,
    api_secret=Config.CLOUDINARY_API_SECRET,
    secure=True,
)


class CloudinaryService:
    def upload_image(self, image_file, folder: str) -> dict:
        result = cloudinary.uploader.upload(
            image_file,
            folder=folder,
            resource_type="image"
        )

        return {
            "image_url": result["secure_url"],
            "image_public_id": result["public_id"],
        }


cloudinary_service = CloudinaryService()