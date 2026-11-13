from __future__ import annotations

from alembic import op
import sqlalchemy as sa

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "tienda",
        sa.Column("tie_id", sa.Integer(), primary_key=True),
        sa.Column("tie_nombre", sa.String(length=100), nullable=False),
        sa.Column("tie_url_api", sa.String(length=255), nullable=True),
        sa.Column("tie_pais", sa.String(length=50), nullable=True),
    )

    op.create_table(
        "categoria_producto",
        sa.Column("cat_id", sa.Integer(), primary_key=True),
        sa.Column("cat_nombre", sa.String(length=100), nullable=False),
        sa.Column("cat_descripcion", sa.Text(), nullable=True),
    )

    op.create_table(
        "usuario",
        sa.Column("usu_id", sa.Integer(), primary_key=True),
        sa.Column("usu_nombre", sa.String(length=100), nullable=False),
        sa.Column("usu_email", sa.String(length=150), nullable=False, unique=True),
        sa.Column("usu_contraseña", sa.String(length=255), nullable=False),
        sa.Column("usu_fecha_registro", sa.DateTime(), server_default=sa.func.now()),
        sa.Column("usu_rol", sa.String(length=50), nullable=False),
    )

    op.create_table(
        "producto",
        sa.Column("pro_id", sa.Integer(), primary_key=True),
        sa.Column("tie_id", sa.Integer(), sa.ForeignKey("tienda.tie_id")),
        sa.Column("pro_nombre", sa.String(length=150), nullable=False),
        sa.Column("pro_marca", sa.String(length=100), nullable=True),
        sa.Column("pro_descripcion", sa.Text(), nullable=True),
        sa.Column("pro_precio", sa.Numeric(10, 2), nullable=False),
        sa.Column("pro_especificaciones", sa.Text(), nullable=True),
        sa.Column("pro_imagen_url", sa.String(length=255), nullable=True),
        sa.Column("pro_disponible", sa.Boolean(), server_default=sa.true(), nullable=False),
    )

    op.create_table(
        "producto_categoria",
        sa.Column("cat_id", sa.Integer(), sa.ForeignKey("categoria_producto.cat_id"), primary_key=True),
        sa.Column("pro_id", sa.Integer(), sa.ForeignKey("producto.pro_id"), primary_key=True),
    )

    op.create_table(
        "plan",
        sa.Column("pla_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("pla_nombre", sa.String(length=100), nullable=False),
        sa.Column("pla_precio", sa.Numeric(10, 2), nullable=False),
        sa.Column("pla_descripcion", sa.Text(), nullable=True),
        sa.Column("pla_estado", sa.Boolean(), server_default=sa.true(), nullable=False),
    )

    op.create_table(
        "carrito",
        sa.Column("car_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("pro_id", sa.Integer(), sa.ForeignKey("producto.pro_id")),
        sa.Column("cantidad", sa.Integer(), nullable=False),
        sa.CheckConstraint("cantidad > 0", name="ck_carrito_quantity_positive"),
    )

    op.create_table(
        "productos_favoritos",
        sa.Column("fav_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("pro_id", sa.Integer(), sa.ForeignKey("producto.pro_id")),
        sa.Column("fecha_agregado", sa.DateTime(), server_default=sa.func.now()),
    )

    op.create_table(
        "metodos_pago",
        sa.Column("met_id", sa.Integer(), primary_key=True),
        sa.Column("tipo_metodo", sa.String(length=50), nullable=False),
        sa.Column("datos_encriptados", sa.Text(), nullable=False),
        sa.Column("fecha_registro_metodo", sa.DateTime(), server_default=sa.func.now()),
    )

    op.create_table(
        "pedido",
        sa.Column("ped_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("met_id", sa.Integer(), sa.ForeignKey("metodos_pago.met_id")),
        sa.Column("estado_pedido", sa.String(length=50), nullable=False),
        sa.Column("fecha_pedido", sa.DateTime(), server_default=sa.func.now()),
        sa.Column("fecha_entrega", sa.DateTime(), nullable=True),
        sa.Column("direccion_envio", sa.Text(), nullable=False),
    )

    op.create_table(
        "detalles_pedido",
        sa.Column("det_id", sa.Integer(), primary_key=True),
        sa.Column("ped_id", sa.Integer(), sa.ForeignKey("pedido.ped_id")),
        sa.Column("pro_id", sa.Integer(), sa.ForeignKey("producto.pro_id")),
        sa.Column("cantidad", sa.Integer(), nullable=False),
        sa.Column("precio_unitario", sa.Numeric(10, 2), nullable=False),
        sa.Column("comision_unitaria", sa.Numeric(10, 2), server_default="0", nullable=False),
        sa.CheckConstraint("cantidad > 0", name="ck_detalles_pedido_quantity_positive"),
    )

    op.create_table(
        "productos_vistos",
        sa.Column("vis_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("pro_id", sa.Integer(), sa.ForeignKey("producto.pro_id")),
        sa.Column("fecha_visto", sa.DateTime(), server_default=sa.func.now()),
    )

    op.create_table(
        "historial_busquedas",
        sa.Column("bus_id", sa.Integer(), primary_key=True),
        sa.Column("usu_id", sa.Integer(), sa.ForeignKey("usuario.usu_id")),
        sa.Column("termino_busqueda", sa.Text(), nullable=False),
        sa.Column("fecha_busqueda", sa.DateTime(), server_default=sa.func.now()),
        sa.Column("resultados_encontrados", sa.Integer(), nullable=True),
    )

    op.create_table(
        "regla_comision",
        sa.Column("reg_id", sa.Integer(), primary_key=True),
        sa.Column("tie_id", sa.Integer(), sa.ForeignKey("tienda.tie_id"), nullable=True),
        sa.Column("cat_id", sa.Integer(), sa.ForeignKey("categoria_producto.cat_id"), nullable=True),
        sa.Column("reg_porcentaje", sa.Numeric(5, 2), nullable=True),
        sa.Column("reg_valor_fijo", sa.Numeric(10, 2), nullable=True),
        sa.Column("reg_epsilon", sa.Numeric(10, 2), server_default="0", nullable=False),
    )


def downgrade() -> None:
    for table in [
        "regla_comision",
        "historial_busquedas",
        "productos_vistos",
        "detalles_pedido",
        "pedido",
        "metodos_pago",
        "productos_favoritos",
        "carrito",
        "plan",
        "producto_categoria",
        "producto",
        "usuario",
        "categoria_producto",
        "tienda",
    ]:
        op.drop_table(table)
