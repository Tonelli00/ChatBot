from app.domain.entities.Product  import Product
from app.infrastructure.persistence.configurations.ProductConfiguration import Products
class ProductMapper:
    def to_domain(self,product:Products) -> Product:
        product_mapped_domain = Product(
            Id=product.Id,
            Name=product.Name,
            TypeId=product.TypeId,
            IsActive=product.IsActive)
        return product_mapped_domain

    def to_model(self,product:Product) -> Products:
        product_mapped_model = Products(
                Id=product.Id,
                Name=product.Name,
                TypeId=product.TypeId,
                IsActive=product.IsActive)
        return product_mapped_model