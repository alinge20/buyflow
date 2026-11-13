from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    DECIMAL,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from .base import Base


class Store(Base):
    __tablename__ = "tienda"

    id = Column("tie_id", Integer, primary_key=True)
    name = Column("tie_nombre", String(100), nullable=False)
    api_url = Column("tie_url_api", String(255))
    country = Column("tie_pais", String(50))

    products = relationship("Product", back_populates="store")


class ProductCategory(Base):
    __tablename__ = "categoria_producto"

    id = Column("cat_id", Integer, primary_key=True)
    name = Column("cat_nombre", String(100), nullable=False)
    description = Column("cat_descripcion", Text)

    products = relationship(
        "Product",
        secondary="producto_categoria",
        back_populates="categories",
        viewonly=True,
    )
    associations = relationship("ProductCategoryAssociation", back_populates="category")


class User(Base):
    __tablename__ = "usuario"

    id = Column("usu_id", Integer, primary_key=True)
    name = Column("usu_nombre", String(100), nullable=False)
    email = Column("usu_email", String(150), unique=True, nullable=False)
    password_hash = Column("usu_contraseña", String(255), nullable=False)
    registered_at = Column("usu_fecha_registro", DateTime, default=datetime.utcnow)
    role = Column("usu_rol", String(50), nullable=False)

    carts = relationship("Cart", back_populates="user")
    favorites = relationship("FavoriteProduct", back_populates="user")
    plans = relationship("Plan", back_populates="user")
    orders = relationship("Order", back_populates="user")
    views = relationship("ViewedProduct", back_populates="user")
    searches = relationship("SearchHistory", back_populates="user")


class Product(Base):
    __tablename__ = "producto"

    id = Column("pro_id", Integer, primary_key=True)
    store_id = Column("tie_id", Integer, ForeignKey("tienda.tie_id"))
    name = Column("pro_nombre", String(150), nullable=False)
    brand = Column("pro_marca", String(100))
    description = Column("pro_descripcion", Text)
    price = Column("pro_precio", DECIMAL(10, 2), nullable=False)
    specifications = Column("pro_especificaciones", Text)
    image_url = Column("pro_imagen_url", String(255))
    available = Column("pro_disponible", Boolean, default=True)

    store = relationship("Store", back_populates="products")
    category_links = relationship("ProductCategoryAssociation", back_populates="product")
    categories = relationship(
        "ProductCategory",
        secondary="producto_categoria",
        back_populates="products",
        viewonly=True,
    )
    cart_items = relationship("Cart", back_populates="product")
    order_details = relationship("OrderDetail", back_populates="product")


class ProductCategoryAssociation(Base):
    __tablename__ = "producto_categoria"

    category_id = Column("cat_id", Integer, ForeignKey("categoria_producto.cat_id"), primary_key=True)
    product_id = Column("pro_id", Integer, ForeignKey("producto.pro_id"), primary_key=True)

    category = relationship("ProductCategory", back_populates="associations")
    product = relationship("Product", back_populates="category_links")


class Plan(Base):
    __tablename__ = "plan"

    id = Column("pla_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    name = Column("pla_nombre", String(100), nullable=False)
    price = Column("pla_precio", DECIMAL(10, 2), nullable=False)
    description = Column("pla_descripcion", Text)
    enabled = Column("pla_estado", Boolean, default=True)

    user = relationship("User", back_populates="plans")


class Cart(Base):
    __tablename__ = "carrito"

    id = Column("car_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    product_id = Column("pro_id", Integer, ForeignKey("producto.pro_id"))
    quantity = Column("cantidad", Integer, nullable=False)

    __table_args__ = (CheckConstraint("cantidad > 0", name="ck_carrito_quantity_positive"),)

    user = relationship("User", back_populates="carts")
    product = relationship("Product", back_populates="cart_items")


class FavoriteProduct(Base):
    __tablename__ = "productos_favoritos"

    id = Column("fav_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    product_id = Column("pro_id", Integer, ForeignKey("producto.pro_id"))
    added_at = Column("fecha_agregado", DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="favorites")
    product = relationship("Product")


class PaymentMethod(Base):
    __tablename__ = "metodos_pago"

    id = Column("met_id", Integer, primary_key=True)
    method_type = Column("tipo_metodo", String(50), nullable=False)
    encrypted_data = Column("datos_encriptados", Text, nullable=False)
    registered_at = Column("fecha_registro_metodo", DateTime, default=datetime.utcnow)

    orders = relationship("Order", back_populates="payment_method")


class Order(Base):
    __tablename__ = "pedido"

    id = Column("ped_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    payment_method_id = Column("met_id", Integer, ForeignKey("metodos_pago.met_id"))
    status = Column("estado_pedido", String(50), nullable=False)
    created_at = Column("fecha_pedido", DateTime, default=datetime.utcnow)
    delivered_at = Column("fecha_entrega", DateTime)
    shipping_address = Column("direccion_envio", Text, nullable=False)

    user = relationship("User", back_populates="orders")
    payment_method = relationship("PaymentMethod", back_populates="orders")
    details = relationship("OrderDetail", back_populates="order")


class OrderDetail(Base):
    __tablename__ = "detalles_pedido"

    id = Column("det_id", Integer, primary_key=True)
    order_id = Column("ped_id", Integer, ForeignKey("pedido.ped_id"))
    product_id = Column("pro_id", Integer, ForeignKey("producto.pro_id"))
    quantity = Column("cantidad", Integer, nullable=False)
    unit_price = Column("precio_unitario", DECIMAL(10, 2), nullable=False)
    commission_unit = Column("comision_unitaria", DECIMAL(10, 2), default=0)

    __table_args__ = (CheckConstraint("cantidad > 0", name="ck_detalles_pedido_quantity_positive"),)

    order = relationship("Order", back_populates="details")
    product = relationship("Product", back_populates="order_details")


class ViewedProduct(Base):
    __tablename__ = "productos_vistos"

    id = Column("vis_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    product_id = Column("pro_id", Integer, ForeignKey("producto.pro_id"))
    viewed_at = Column("fecha_visto", DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="views")
    product = relationship("Product")


class SearchHistory(Base):
    __tablename__ = "historial_busquedas"

    id = Column("bus_id", Integer, primary_key=True)
    user_id = Column("usu_id", Integer, ForeignKey("usuario.usu_id"))
    term = Column("termino_busqueda", Text, nullable=False)
    searched_at = Column("fecha_busqueda", DateTime, default=datetime.utcnow)
    results_found = Column("resultados_encontrados", Integer)

    user = relationship("User", back_populates="searches")


class CommissionRule(Base):
    __tablename__ = "regla_comision"

    id = Column("reg_id", Integer, primary_key=True)
    store_id = Column("tie_id", Integer, ForeignKey("tienda.tie_id"), nullable=True)
    category_id = Column("cat_id", Integer, ForeignKey("categoria_producto.cat_id"), nullable=True)
    percentage = Column("reg_porcentaje", DECIMAL(5, 2), nullable=True)
    fixed_amount = Column("reg_valor_fijo", DECIMAL(10, 2), nullable=True)
    epsilon = Column("reg_epsilon", DECIMAL(10, 2), nullable=False, default=0)

    store = relationship("Store")
    category = relationship("ProductCategory")

    __table_args__ = (
        CheckConstraint(
            "(reg_porcentaje IS NOT NULL) OR (reg_valor_fijo IS NOT NULL)",
            name="ck_regla_comision_amount",
        ),
    )
