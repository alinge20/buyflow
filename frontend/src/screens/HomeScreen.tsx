import React from 'react';
import { ScrollView, View, Image } from 'react-native';
import { Card, Text, useTheme, Button, Snackbar } from 'react-native-paper';
import { useCart } from '@/hooks/useCart';
import { formatCOP } from '@/utils/format';
import ImageWithFallback from '@/components/ImageWithFallback';

const HomeScreen: React.FC = () => {
  const theme = useTheme();
  const { addToCart } = useCart();
  const [snackbarVisible, setSnackbarVisible] = React.useState(false);

  // Productos destacados con datos reales
  const featuredProducts = [
    {
      id: 1,
      name: 'iPhone 15 Pro',
      price: 1099.00,
      image: 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600&h=400&fit=crop&crop=center',
      description: 'El último iPhone con chip A17 Pro y cámara de 48MP.'
    },
    {
      id: 2,
      name: 'MacBook Air M2',
      price: 1199.00,
      image: 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&h=400&fit=crop&crop=center',
      description: 'Laptop ultradelgada con chip M2 y batería de larga duración.'
    },
    {
      id: 3,
      name: 'AirPods Pro',
      price: 249.00,
      image: 'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=600&h=400&fit=crop&crop=center',
      description: 'Audífonos inalámbricos con cancelación de ruido activa.'
    },
    {
      id: 4,
      name: 'iPad Pro 12.9"',
      price: 1099.00,
      image: 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=600&h=400&fit=crop&crop=center',
      description: 'Tablet profesional con pantalla Liquid Retina XDR.'
    },
    {
      id: 5,
      name: 'Apple Watch Series 9',
      price: 399.00,
      image: 'https://images.unsplash.com/photo-1579586337278-3f436f25d4d0?w=600&h=400&fit=crop&crop=center',
      description: 'Smartwatch avanzado con monitoreo de salud completo.'
    },
    {
      id: 6,
      name: 'Nike Air Max 90',
      price: 120.00,
      image: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&h=400&fit=crop&crop=center',
      description: 'Zapatillas clásicas con amortiguación Air Max visible.'
    },
    {
      id: 7,
      name: 'Samsung 55" QLED TV',
      price: 799.00,
      image: 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=600&h=400&fit=crop&crop=center',
      description: 'Televisor 4K con tecnología QLED y HDR10+.'
    },
    {
      id: 8,
      name: 'Sony WH-1000XM4',
      price: 349.00,
      image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&h=400&fit=crop&crop=center',
      description: 'Audífonos inalámbricos premium con cancelación de ruido.'
    },
    {
      id: 9,
      name: 'Gaming Chair Pro',
      price: 299.00,
      image: 'https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=600&h=400&fit=crop&crop=center',
      description: 'Silla gamer ergonómica con soporte lumbar ajustable.'
    },
    {
      id: 10,
      name: 'Mechanical Keyboard',
      price: 159.00,
      image: 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&h=400&fit=crop&crop=center',
      description: 'Teclado mecánico RGB con switches Cherry MX.'
    },
    {
      id: 11,
      name: 'Wireless Mouse',
      price: 79.00,
      image: 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=600&h=400&fit=crop&crop=center',
      description: 'Mouse inalámbrico de precisión para gaming y trabajo.'
    },
    {
      id: 12,
      name: 'Smart Home Hub',
      price: 199.00,
      image: 'https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=600&h=400&fit=crop&crop=center',
      description: 'Centro de control inteligente para el hogar conectado.'
    }
  ];

  const handleAddToCart = (product: any) => {
    addToCart(product, 1);
    setSnackbarVisible(true);
  };

  return (
    <ScrollView contentContainerStyle={{ padding: 16, gap: 12, alignItems: 'center' }}
      style={{ backgroundColor: theme.colors.background }}>
      <View style={{ width: '100%', maxWidth: 960 }}>
        {/* Hero banner */}
        <Card style={{ marginBottom: 20, overflow: 'hidden' }}>
          <View style={{ position: 'relative' }}>
            <Image
              source={{ uri: 'https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=1200&q=80&auto=format&fit=crop' }}
              style={{ width: '100%', height: 260 }}
            />
            <View style={{ position: 'absolute', left: 16, bottom: 16, backgroundColor: 'rgba(0,0,0,0.45)', padding: 12, borderRadius: 8 }}>
              <Text variant="headlineSmall" style={{ color: '#fff', marginBottom: 6 }}>Todo lo que quieres, en un solo lugar</Text>
              <Text style={{ color: '#fff' }}>Ofertas, marcas y recomendaciones personalizadas.</Text>
              <Button mode="contained" style={{ marginTop: 10, alignSelf: 'flex-start' }}>Ver ofertas</Button>
            </View>
          </View>
        </Card>

        {/* Categorías destacadas */}
        <Text variant="titleLarge" style={{ marginBottom: 12 }}>Categorías</Text>
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 12, marginBottom: 20 }}>
          {[
            { title: 'Tecnología', img: 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=600&q=80&auto=format&fit=crop' },
            { title: 'Hogar', img: 'https://images.unsplash.com/photo-1505692794403-34d4982a36b1?w=600&q=80&auto=format&fit=crop' },
            { title: 'Moda', img: 'https://images.unsplash.com/photo-1520975940208-bd2c6ea0a89a?w=600&q=80&auto=format&fit=crop' },
            { title: 'Deportes', img: 'https://images.unsplash.com/photo-1517649763962-0c623066013b?w=600&q=80&auto=format&fit=crop' },
          ].map((c) => (
            <Card key={c.title} style={{ width: 280, overflow: 'hidden' }}>
              <ImageWithFallback source={{ uri: c.img }} style={{ width: '100%', height: 140 }} />
              <Card.Title title={c.title} />
            </Card>
          ))}
        </View>

        {/* Productos destacados */}
        <Text variant="titleLarge" style={{ marginBottom: 12 }}>Productos Destacados</Text>
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 12 }}>
          {featuredProducts.map((product) => (
            <Card key={product.id} style={{ width: 280 }}>
              <ImageWithFallback 
                source={{ uri: product.image }} 
                style={{ width: '100%', height: 180 }} 
              />
              <Card.Title 
                title={product.name} 
                subtitle={formatCOP(product.price)} 
              />
              <Card.Content>
                <Text style={{ color: theme.colors.onSurfaceVariant, marginBottom: 8 }}>
                  {product.description}
                </Text>
              </Card.Content>
              <Card.Actions>
                <Button 
                  mode="contained" 
                  onPress={() => handleAddToCart(product)}
                  style={{ flex: 1, marginHorizontal: 8 }}
                >
                  Agregar al Carrito
                </Button>
              </Card.Actions>
            </Card>
          ))}
        </View>
      </View>
      
      <Snackbar
        visible={snackbarVisible}
        onDismiss={() => setSnackbarVisible(false)}
        duration={2000}
      >
        ¡Producto agregado al carrito!
      </Snackbar>
    </ScrollView>
  );
};

export default HomeScreen;
