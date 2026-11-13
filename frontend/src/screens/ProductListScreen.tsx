import React, { useEffect, useState } from 'react';
import { FlatList, View, useWindowDimensions } from 'react-native';
import { Card, Text, ActivityIndicator, useTheme, Button, Snackbar } from 'react-native-paper';
import { formatCOP } from '@/utils/format';
import ImageWithFallback from '@/components/ImageWithFallback';

import api from '@/services/api';
import { useCart } from '@/hooks/useCart';

interface Product {
  id: number;
  name: string;
  price: string;
  image_url?: string;
  description?: string;
  brand?: string;
}

const ProductListScreen: React.FC = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [snackMessage, setSnackMessage] = useState<string | null>(null);
  const [snackVisible, setSnackVisible] = useState(false);
  const { addToCart } = useCart();

  // Productos adicionales de respaldo si la API no tiene suficientes
  const fallbackProducts: Product[] = [
    {
      id: 1001,
      name: 'iPhone 15 Pro Max',
      price: '1299.00',
      image_url: 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=600&h=400&fit=crop&crop=center',
      description: 'El iPhone más avanzado con titanio y cámara pro.',
      brand: 'Apple'
    },
    {
      id: 1002,
      name: 'Samsung Galaxy S24 Ultra',
      price: '1199.00',
      image_url: 'https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600&h=400&fit=crop&crop=center',
      description: 'Smartphone flagship con S Pen integrado.',
      brand: 'Samsung'
    },
    {
      id: 1003,
      name: 'MacBook Pro 16"',
      price: '2499.00',
      image_url: 'https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=600&h=400&fit=crop&crop=center',
      description: 'Laptop profesional con chip M3 Pro.',
      brand: 'Apple'
    },
    {
      id: 1004,
      name: 'Sony WH-1000XM5',
      price: '399.00',
      image_url: 'https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600&h=400&fit=crop&crop=center',
      description: 'Auriculares premium con cancelación de ruido.',
      brand: 'Sony'
    },
    {
      id: 1005,
      name: 'Nintendo Switch OLED',
      price: '349.00',
      image_url: 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=600&h=400&fit=crop&crop=center',
      description: 'Consola híbrida con pantalla OLED vibrante.',
      brand: 'Nintendo'
    },
    {
      id: 1006,
      name: 'iPad Air',
      price: '599.00',
      image_url: 'https://images.unsplash.com/photo-1561154464-82e9adf32764?w=600&h=400&fit=crop&crop=center',
      description: 'Tablet versátil con chip M1 y Apple Pencil.',
      brand: 'Apple'
    },
    {
      id: 1007,
      name: 'AirPods Pro 2',
      price: '249.00',
      image_url: 'https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600&h=400&fit=crop&crop=center',
      description: 'Auriculares inalámbricos con audio espacial.',
      brand: 'Apple'
    },
    {
      id: 1008,
      name: 'Samsung Monitor 4K',
      price: '329.00',
      image_url: 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=600&h=400&fit=crop&crop=center',
      description: 'Monitor 4K de 27" para trabajo y gaming.',
      brand: 'Samsung'
    },
    {
      id: 1009,
      name: 'Logitech MX Master 3',
      price: '99.00',
      image_url: 'https://images.unsplash.com/photo-1563297007-0686b7003af7?w=600&h=400&fit=crop&crop=center',
      description: 'Mouse ergonómico para productividad.',
      brand: 'Logitech'
    },
    {
      id: 1010,
      name: 'Mechanical Keyboard RGB',
      price: '159.00',
      image_url: 'https://images.unsplash.com/photo-1541140532154-b024d705b90a?w=600&h=400&fit=crop&crop=center',
      description: 'Teclado mecánico gaming con switches azules.',
      brand: 'Corsair'
    },
    {
      id: 1011,
      name: 'Webcam 4K',
      price: '129.00',
      image_url: 'https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=600&h=400&fit=crop&crop=center',
      description: 'Cámara web 4K para streaming y videollamadas.',
      brand: 'Logitech'
    },
    {
      id: 1012,
      name: 'Drone DJI Mini 4',
      price: '759.00',
      image_url: 'https://images.unsplash.com/photo-1507582020474-9a35b7d455d9?w=600&h=400&fit=crop&crop=center',
      description: 'Drone compacto con cámara 4K y estabilización.',
      brand: 'DJI'
    }
  ];

  useEffect(() => {
    const loadProducts = async () => {
      try {
        const response = await api.get('/productos');
        const apiProducts = response.data || [];
        
        // Combinar productos de la API con productos de respaldo
        const allProducts = [...apiProducts, ...fallbackProducts];
        
        // Remover duplicados basado en el nombre usando Set
        const seenNames = new Set();
        const uniqueProducts = allProducts.filter(product => {
          if (seenNames.has(product.name)) {
            return false;
          }
          seenNames.add(product.name);
          return true;
        });
        
        setProducts(uniqueProducts);
      } catch (error) {
        console.error('Error loading products:', error);
        // Si falla la API, usar solo los productos de respaldo
        setProducts(fallbackProducts);
      } finally {
        setLoading(false);
      }
    };

    loadProducts();
  }, []);

  const handleAddToCart = async (product: Product) => {
    try {
      // Crear un objeto producto completo para el carrito
      const productForCart = {
        id: product.id,
        name: product.name,
        price: parseFloat(product.price),
        image: product.image_url,
        description: product.description
      };
      
      // Intentar agregar por ID; si falla por ID inexistente, buscar por nombre
      try {
        await addToCart(productForCart, 1);
        setSnackMessage('¡Producto agregado al carrito exitosamente!');
        setSnackVisible(true);
        return;
      } catch (err: any) {
        const status = err?.response?.status;
        if (status !== 404 && status !== 400) throw err;
      }

      // Buscar en la API por nombre para obtener un ID real
      const res = await api.get('/productos', { params: { search: product.name } });
      const found = (res.data || []).find((p: any) => (p.name || '').toLowerCase().includes(product.name.toLowerCase()));
      if (!found) {
        setSnackMessage('Producto no disponible actualmente');
        setSnackVisible(true);
        return;
      }
      await addToCart(found.id, 1);
      setSnackMessage('¡Producto agregado al carrito!');
      setSnackVisible(true);
    } catch (error) {
      console.error('Error adding to cart:', error);
      // Mensaje más claro para 401 (no autenticado)
      const isAuth = (error as any)?.response?.status === 401;
      setSnackMessage(isAuth ? 'Inicia sesión para agregar productos al carrito' : 'Error al agregar al carrito. Inténtalo de nuevo.');
      setSnackVisible(true);
    }
  };

  const theme = useTheme();
  const { width } = useWindowDimensions();
  const isWide = width >= 768;
  const numColumns = isWide ? 2 : 1;
  
  if (loading) return <ActivityIndicator style={{ marginTop: 32 }} />;

  return (
    <View style={{ flex: 1, backgroundColor: theme.colors.background }}>
      <FlatList
        data={products}
        keyExtractor={(item) => item.id.toString()}
        numColumns={numColumns}
        key={numColumns} // Force re-render when columns change
        contentContainerStyle={{ padding: 16 }}
        renderItem={({ item }) => (
          <Card style={{ 
            flex: 1,
            margin: 6,
            borderTopWidth: 3, 
            borderTopColor: theme.colors.primary,
            maxWidth: isWide ? (width - 48) / 2 : undefined 
          }}>
            {item.image_url && (
              <ImageWithFallback 
                source={{ uri: item.image_url }} 
                style={{ width: '100%', height: 180 }}
              />
            )}
            <Card.Content style={{ paddingVertical: 12 }}>
              <Text variant="titleMedium" style={{ fontWeight: 'bold', marginBottom: 4 }}>
                {item.name}
              </Text>
              {item.brand && (
                <Text variant="bodySmall" style={{ color: theme.colors.onSurfaceVariant, marginBottom: 4 }}>
                  {item.brand}
                </Text>
              )}
              <Text variant="titleLarge" style={{ color: theme.colors.primary, fontWeight: 'bold', marginBottom: 8 }}>
                {formatCOP(parseFloat(item.price))}
              </Text>
              <Text variant="bodySmall" style={{ color: theme.colors.onSurfaceVariant, marginBottom: 12 }}>
                {item.description || 'Producto de alta calidad con excelentes características.'}
              </Text>
              <Button 
                mode="contained" 
                onPress={() => handleAddToCart(item)}
                style={{ borderRadius: 8 }}
              >
                Agregar al Carrito
              </Button>
            </Card.Content>
          </Card>
        )}
        ListEmptyComponent={
          <View style={{ padding: 32, alignItems: 'center' }}>
            <Text variant="headlineSmall" style={{ color: theme.colors.onSurfaceVariant }}>
              No hay productos disponibles
            </Text>
          </View>
        }
      />
      
      <Snackbar
        visible={snackVisible}
        onDismiss={() => setSnackVisible(false)}
        duration={3000}
        style={{ backgroundColor: snackMessage?.includes('Error') ? theme.colors.error : theme.colors.primary }}
      >
        {snackMessage}
      </Snackbar>
    </View>
  );
};

export default ProductListScreen;
