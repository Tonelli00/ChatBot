from app.domain.entities.ProductType import ProductType as PT
from app.infrastructure.persistence.configurations.ProductTypeConfiguration import ProductType
class ProductTypeMapper:
    def to_domain(self,product_type:ProductType) -> PT:
        product_type_domain = PT(
            Id=product_type.Id,
            Name=product_type.Name)
        return product_type_domain

    def to_model(self,product_type:PT) -> ProductType:
        product_type_model = ProductType(Id=product_type.Id,Name=product_type.Name)
        return product_type_model
