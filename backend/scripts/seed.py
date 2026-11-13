from __future__ import annotations

from decimal import Decimal

from sqlalchemy import insert

from app.domain.models.base import Base
from app.domain.models.tables import (
    Cart,
    FavoriteProduct,
    Order,
    OrderDetail,
    PaymentMethod,
    Plan,
    Product,
    ProductCategory,
    ProductCategoryAssociation,
    SearchHistory,
    Store,
    User,
    ViewedProduct,
)
from app.infra.db.session import engine, SessionLocal
from app.services.auth.service import hash_password


def seed() -> None:
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        session.add_all(
            [
                Store(name="Amazon", api_url="https://api.amazon.com", country="USA"),
                Store(name="MercadoLibre", api_url="https://api.mercadolibre.com", country="Argentina"),
                Store(name="Alkosto", api_url="https://api.alkosto.com", country="Colombia"),
                Store(name="eBay", api_url="https://api.ebay.com", country="USA"),
                Store(name="Falabella", api_url="https://api.falabella.com", country="Chile"),
            ]
        )
        session.flush()

        categories = [
            ProductCategory(name="Electrónica", description="Dispositivos electrónicos"),
            ProductCategory(name="Ropa", description="Vestimenta de moda"),
            ProductCategory(name="Hogar", description="Artículos para el hogar"),
            ProductCategory(name="Deportes", description="Equipos deportivos"),
            ProductCategory(name="Libros", description="Libros físicos y digitales"),
        ]
        session.add_all(categories)
        session.flush()

        users = [
            ("Carlos Pérez", "carlos@gmail.com", "123456", "cliente"),
            ("Ana Gómez", "ana@gmail.com", "abcdef", "cliente"),
            ("Luis Torres", "luis@gmail.com", "qwerty", "admin"),
            ("María López", "maria@gmail.com", "xyz123", "cliente"),
            ("Pedro Ruiz", "pedro@gmail.com", "password", "cliente"),
        ]
        user_entities = []
        for name, email, password, role in users:
            user_entities.append(
                User(name=name, email=email, password_hash=hash_password(password), role=role)
            )
        session.add_all(user_entities)
        session.flush()

        products = [
            Product(
                store_id=1,
                name="iPhone 14",
                brand="Apple",
                description="Smartphone de última generación",
                price=Decimal("4500.00"),
                image_url="iphone14.jpg",
            ),
            Product(
                store_id=2,
                name="Camiseta Nike",
                brand="Nike",
                description="Camiseta deportiva",
                price=Decimal("120.00"),
                image_url="camiseta_nike.jpg",
            ),
            Product(
                store_id=3,
                name="Licuadora Oster",
                brand="Oster",
                description="Licuadora 5 velocidades",
                price=Decimal("350.00"),
                image_url="licuadora.jpg",
            ),
            Product(
                store_id=4,
                name="Balón de fútbol",
                brand="Adidas",
                description="Balón oficial FIFA",
                price=Decimal("250.00"),
                image_url="balon.jpg",
            ),
            Product(
                store_id=5,
                name="Libro Cien Años de Soledad",
                brand="Planeta",
                description="Edición especial",
                price=Decimal("80.00"),
                image_url="cien_anos.jpg",
            ),
        ]
        session.add_all(products)
        session.flush()

        associations = [
            ProductCategoryAssociation(category_id=1, product_id=1),
            ProductCategoryAssociation(category_id=2, product_id=2),
            ProductCategoryAssociation(category_id=3, product_id=3),
            ProductCategoryAssociation(category_id=4, product_id=4),
            ProductCategoryAssociation(category_id=5, product_id=5),
        ]
        session.add_all(associations)

        plans = [
            Plan(user_id=1, name="Plan Básico", price=Decimal("10.00"), description="Acceso limitado"),
            Plan(user_id=2, name="Plan Premium", price=Decimal("25.00"), description="Acceso completo"),
            Plan(user_id=3, name="Plan Gratis", price=Decimal("0.00"), description="Acceso restringido"),
            Plan(user_id=4, name="Plan Familiar", price=Decimal("50.00"), description="Acceso para 4 usuarios"),
            Plan(user_id=5, name="Plan Empresarial", price=Decimal("100.00"), description="Acceso corporativo"),
        ]
        session.add_all(plans)

        carts = [
            Cart(user_id=1, product_id=1, quantity=1),
            Cart(user_id=1, product_id=2, quantity=2),
            Cart(user_id=2, product_id=3, quantity=1),
            Cart(user_id=3, product_id=4, quantity=1),
            Cart(user_id=4, product_id=5, quantity=3),
        ]
        session.add_all(carts)

        favorites = [
            FavoriteProduct(user_id=1, product_id=1),
            FavoriteProduct(user_id=1, product_id=5),
            FavoriteProduct(user_id=2, product_id=2),
            FavoriteProduct(user_id=3, product_id=3),
            FavoriteProduct(user_id=4, product_id=4),
        ]
        session.add_all(favorites)

        payment_methods = [
            PaymentMethod(method_type="Tarjeta Crédito", encrypted_data="**1111"),
            PaymentMethod(method_type="PayPal", encrypted_data="cuenta@paypal.com"),
            PaymentMethod(method_type="Nequi", encrypted_data="**5555"),
            PaymentMethod(method_type="Bancolombia", encrypted_data="**2222"),
            PaymentMethod(method_type="Tarjeta Débito", encrypted_data="**3333"),
        ]
        session.add_all(payment_methods)
        session.flush()

        orders = [
            Order(user_id=1, payment_method_id=1, status="Enviado", shipping_address="Calle 123"),
            Order(user_id=2, payment_method_id=2, status="Pendiente", shipping_address="Carrera 45"),
            Order(user_id=3, payment_method_id=3, status="Entregado", shipping_address="Avenida 10"),
            Order(user_id=4, payment_method_id=4, status="Cancelado", shipping_address="Calle 50"),
            Order(user_id=5, payment_method_id=5, status="Enviado", shipping_address="Carrera 100"),
        ]
        session.add_all(orders)
        session.flush()

        details = [
            OrderDetail(order_id=1, product_id=1, quantity=1, unit_price=Decimal("4500.00"), commission_unit=Decimal("100.00")),
            OrderDetail(order_id=2, product_id=2, quantity=2, unit_price=Decimal("120.00"), commission_unit=Decimal("10.00")),
            OrderDetail(order_id=3, product_id=3, quantity=1, unit_price=Decimal("350.00"), commission_unit=Decimal("15.00")),
            OrderDetail(order_id=4, product_id=4, quantity=1, unit_price=Decimal("250.00"), commission_unit=Decimal("5.00")),
            OrderDetail(order_id=5, product_id=5, quantity=3, unit_price=Decimal("80.00"), commission_unit=Decimal("2.00")),
        ]
        session.add_all(details)

        views = [
            ViewedProduct(user_id=1, product_id=1),
            ViewedProduct(user_id=1, product_id=2),
            ViewedProduct(user_id=2, product_id=3),
            ViewedProduct(user_id=3, product_id=4),
            ViewedProduct(user_id=4, product_id=5),
        ]
        session.add_all(views)

        searches = [
            SearchHistory(user_id=1, term="iPhone", results_found=5),
            SearchHistory(user_id=2, term="Camisetas", results_found=10),
            SearchHistory(user_id=3, term="Licuadora", results_found=3),
            SearchHistory(user_id=4, term="Balón", results_found=2),
            SearchHistory(user_id=5, term="Libro", results_found=7),
        ]
        session.add_all(searches)

        session.commit()


if __name__ == "__main__":
    seed()
