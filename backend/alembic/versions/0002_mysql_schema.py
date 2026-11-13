"""Initial MySQL schema

Revision ID: 0002
Revises: 0001_initial_schema
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision = '0002'
down_revision = '0001_initial_schema'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create tienda table
    op.create_table('tienda',
        sa.Column('tie_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('tie_nombre', mysql.VARCHAR(length=100), nullable=False),
        sa.Column('tie_url_api', mysql.VARCHAR(length=255), nullable=True),
        sa.Column('tie_pais', mysql.VARCHAR(length=50), nullable=True),
        sa.PrimaryKeyConstraint('tie_id')
    )
    
    # Create categoria_producto table
    op.create_table('categoria_producto',
        sa.Column('cat_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('cat_nombre', mysql.VARCHAR(length=100), nullable=False),
        sa.Column('cat_descripcion', mysql.TEXT(), nullable=True),
        sa.PrimaryKeyConstraint('cat_id')
    )
    
    # Create usuario table
    op.create_table('usuario',
        sa.Column('usu_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_nombre', mysql.VARCHAR(length=100), nullable=False),
        sa.Column('usu_email', mysql.VARCHAR(length=150), nullable=False),
        sa.Column('usu_contraseña', mysql.VARCHAR(length=255), nullable=False),
        sa.Column('usu_fecha_registro', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.Column('usu_rol', mysql.VARCHAR(length=50), nullable=False),
        sa.PrimaryKeyConstraint('usu_id'),
        sa.UniqueConstraint('usu_email')
    )
    
    # Create producto table
    op.create_table('producto',
        sa.Column('pro_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('tie_id', mysql.INTEGER(), nullable=True),
        sa.Column('pro_nombre', mysql.VARCHAR(length=150), nullable=False),
        sa.Column('pro_marca', mysql.VARCHAR(length=100), nullable=True),
        sa.Column('pro_descripcion', mysql.TEXT(), nullable=True),
        sa.Column('pro_precio', mysql.DECIMAL(precision=10, scale=2), nullable=False),
        sa.Column('pro_especificaciones', mysql.TEXT(), nullable=True),
        sa.Column('pro_imagen_url', mysql.VARCHAR(length=255), nullable=True),
        sa.Column('pro_disponible', mysql.BOOLEAN(), server_default=sa.text('TRUE'), nullable=True),
        sa.ForeignKeyConstraint(['tie_id'], ['tienda.tie_id'], ),
        sa.PrimaryKeyConstraint('pro_id')
    )
    
    # Create producto_categoria table
    op.create_table('producto_categoria',
        sa.Column('cat_id', mysql.INTEGER(), nullable=False),
        sa.Column('pro_id', mysql.INTEGER(), nullable=False),
        sa.ForeignKeyConstraint(['cat_id'], ['categoria_producto.cat_id'], ),
        sa.ForeignKeyConstraint(['pro_id'], ['producto.pro_id'], ),
        sa.PrimaryKeyConstraint('cat_id', 'pro_id')
    )
    
    # Create plan table
    op.create_table('plan',
        sa.Column('pla_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('pla_nombre', mysql.VARCHAR(length=100), nullable=False),
        sa.Column('pla_precio', mysql.DECIMAL(precision=10, scale=2), nullable=False),
        sa.Column('pla_descripcion', mysql.TEXT(), nullable=True),
        sa.Column('pla_estado', mysql.BOOLEAN(), server_default=sa.text('TRUE'), nullable=True),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('pla_id')
    )
    
    # Create carrito table
    op.create_table('carrito',
        sa.Column('car_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('pro_id', mysql.INTEGER(), nullable=True),
        sa.Column('cantidad', mysql.INTEGER(), nullable=False),
        sa.CheckConstraint('cantidad > 0', name='ck_carrito_quantity_positive'),
        sa.ForeignKeyConstraint(['pro_id'], ['producto.pro_id'], ),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('car_id')
    )
    
    # Create productos_favoritos table
    op.create_table('productos_favoritos',
        sa.Column('fav_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('pro_id', mysql.INTEGER(), nullable=True),
        sa.Column('fecha_agregado', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['pro_id'], ['producto.pro_id'], ),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('fav_id')
    )
    
    # Create metodos_pago table
    op.create_table('metodos_pago',
        sa.Column('met_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('tipo_metodo', mysql.VARCHAR(length=50), nullable=False),
        sa.Column('datos_encriptados', mysql.TEXT(), nullable=False),
        sa.Column('fecha_registro_metodo', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.PrimaryKeyConstraint('met_id')
    )
    
    # Create pedido table
    op.create_table('pedido',
        sa.Column('ped_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('met_id', mysql.INTEGER(), nullable=True),
        sa.Column('estado_pedido', mysql.VARCHAR(length=50), nullable=False),
        sa.Column('fecha_pedido', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.Column('fecha_entrega', mysql.TIMESTAMP(), nullable=True),
        sa.Column('direccion_envio', mysql.TEXT(), nullable=False),
        sa.ForeignKeyConstraint(['met_id'], ['metodos_pago.met_id'], ),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('ped_id')
    )
    
    # Create detalles_pedido table
    op.create_table('detalles_pedido',
        sa.Column('det_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('ped_id', mysql.INTEGER(), nullable=True),
        sa.Column('pro_id', mysql.INTEGER(), nullable=True),
        sa.Column('cantidad', mysql.INTEGER(), nullable=False),
        sa.Column('precio_unitario', mysql.DECIMAL(precision=10, scale=2), nullable=False),
        sa.Column('comision_unitaria', mysql.DECIMAL(precision=10, scale=2), server_default=sa.text('0'), nullable=True),
        sa.CheckConstraint('cantidad > 0', name='ck_detalles_pedido_quantity_positive'),
        sa.ForeignKeyConstraint(['ped_id'], ['pedido.ped_id'], ),
        sa.ForeignKeyConstraint(['pro_id'], ['producto.pro_id'], ),
        sa.PrimaryKeyConstraint('det_id')
    )
    
    # Create productos_vistos table
    op.create_table('productos_vistos',
        sa.Column('vis_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('pro_id', mysql.INTEGER(), nullable=True),
        sa.Column('fecha_visto', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['pro_id'], ['producto.pro_id'], ),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('vis_id')
    )
    
    # Create historial_busquedas table
    op.create_table('historial_busquedas',
        sa.Column('bus_id', mysql.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('usu_id', mysql.INTEGER(), nullable=True),
        sa.Column('termino_busqueda', mysql.TEXT(), nullable=False),
        sa.Column('fecha_busqueda', mysql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.Column('resultados_encontrados', mysql.INTEGER(), nullable=True),
        sa.ForeignKeyConstraint(['usu_id'], ['usuario.usu_id'], ),
        sa.PrimaryKeyConstraint('bus_id')
    )


def downgrade() -> None:
    op.drop_table('historial_busquedas')
    op.drop_table('productos_vistos')
    op.drop_table('detalles_pedido')
    op.drop_table('pedido')
    op.drop_table('metodos_pago')
    op.drop_table('productos_favoritos')
    op.drop_table('carrito')
    op.drop_table('plan')
    op.drop_table('producto_categoria')
    op.drop_table('producto')
    op.drop_table('usuario')
    op.drop_table('categoria_producto')
    op.drop_table('tienda')
