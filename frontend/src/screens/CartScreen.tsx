import React, { useEffect, useState } from 'react';
import { FlatList, View } from 'react-native';
import { Button, Card, Text, useTheme, IconButton, Snackbar } from 'react-native-paper';
import ImageWithFallback from '@/components/ImageWithFallback';
import { formatCOP } from '@/utils/format';

import api from '@/services/api';
import { useCart } from '@/hooks/useCart';

interface CartItem {
  id: number;
  product: {
    id: number;
    name: string;
    price: string;
    image?: string;
  };
  quantity: number;
}

const CartScreen: React.FC = () => {
  const [items, setItems] = useState<CartItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [snackbarVisible, setSnackbarVisible] = useState(false);
  const [snackbarMessage, setSnackbarMessage] = useState('');
  const { removeFromCart, updateQuantity } = useCart();

  const loadCartItems = async () => {
    try {
      const response = await api.get('/carrito');
      setItems(response.data);
    } catch (error) {
      console.error('Error loading cart:', error);
      setItems([]);
    }
  };

  useEffect(() => {
    loadCartItems();
  }, []);

  const total = items.reduce((sum, item) => sum + Number(item.product.price) * item.quantity, 0);

  const handleQuantityChange = async (itemId: number, newQuantity: number) => {
    if (newQuantity === 0) {
      await handleRemoveItem(itemId);
      return;
    }

    try {
      await updateQuantity(itemId, newQuantity);
      await loadCartItems(); // Reload cart items
    } catch (error) {
      console.error('Error updating quantity:', error);
    }
  };

  const handleRemoveItem = async (itemId: number) => {
    try {
      await removeFromCart(itemId);
      await loadCartItems(); // Reload cart items
      showSnackbar('Producto eliminado del carrito');
    } catch (error) {
      console.error('Error removing item:', error);
    }
  };

  const handleCheckout = async () => {
    if (items.length === 0) {
      showSnackbar('El carrito está vacío');
      return;
    }

    setLoading(true);
    try {
      // Realizar checkout usando el backend
      await api.post('/carrito/checkout', {
        payment_method_id: 1,
        shipping_address: 'Dirección de entrega',
      });
      
      setItems([]);
      showSnackbar('¡Pedido creado exitosamente! Revisa la sección de Pedidos.');
    } catch (error) {
      console.error('Error creating order:', error);
      const isAuth = (error as any)?.response?.status === 401;
      showSnackbar(isAuth ? 'Inicia sesión para pagar el carrito' : 'Error al procesar el pedido');
    } finally {
      setLoading(false);
    }
  };

  const showSnackbar = (message: string) => {
    setSnackbarMessage(message);
    setSnackbarVisible(true);
  };

  const theme = useTheme();
  
  return (
    <View style={{ flex: 1, backgroundColor: theme.colors.background }}>
      <FlatList
        data={items}
        keyExtractor={(item) => item.id.toString()}
        contentContainerStyle={{ padding: 16 }}
        renderItem={({ item }) => (
          <Card style={{ marginBottom: 12, borderLeftWidth: 4, borderLeftColor: theme.colors.primary }}>
            <View style={{ flexDirection: 'row', alignItems: 'center' }}>
              <ImageWithFallback 
                source={{ uri: (item.product as any).image || (item.product as any).image_url || '' }} 
                style={{ width: 80, height: 80, margin: 8, borderRadius: 8 }} 
                fallbackHeight={80}
              />
              <View style={{ flex: 1 }}>
                <Card.Title 
                  title={item.product.name} 
                  subtitle={`$${Number(item.product.price).toFixed(2)} c/u`} 
                />
                <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 16 }}>
                  <IconButton 
                    icon="minus" 
                    onPress={() => handleQuantityChange(item.id, item.quantity - 1)}
                    style={{ backgroundColor: theme.colors.surfaceVariant }}
                  />
                  <Text variant="titleMedium" style={{ marginHorizontal: 16, minWidth: 30, textAlign: 'center' }}>
                    {item.quantity}
                  </Text>
                  <IconButton 
                    icon="plus" 
                    onPress={() => handleQuantityChange(item.id, item.quantity + 1)}
                    style={{ backgroundColor: theme.colors.surfaceVariant }}
                  />
                  <View style={{ flex: 1 }} />
                  <Text variant="titleMedium" style={{ fontWeight: 'bold' }}>
                    {formatCOP(Number(item.product.price) * item.quantity)}
                  </Text>
                  <IconButton 
                    icon="delete" 
                    onPress={() => handleRemoveItem(item.id)}
                    iconColor={theme.colors.error}
                  />
                </View>
              </View>
            </View>
          </Card>
        )}
        ListEmptyComponent={
          <View style={{ alignItems: 'center', padding: 32 }}>
            <Text variant="headlineSmall" style={{ color: theme.colors.onSurfaceVariant }}>
              Carrito vacío
            </Text>
            <Text style={{ marginTop: 8, textAlign: 'center', color: theme.colors.onSurfaceVariant }}>
              Agrega productos desde la sección de Productos o desde Inicio
            </Text>
          </View>
        }
      />
      {items.length > 0 && (
        <View style={{ 
          padding: 16, 
          borderTopWidth: 1, 
          borderTopColor: theme.colors.outline, 
          backgroundColor: theme.colors.surface,
          elevation: 8
        }}>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
            <Text variant="titleLarge">Total:</Text>
            <Text variant="titleLarge" style={{ fontWeight: 'bold', color: theme.colors.primary }}>
              {formatCOP(total)}
            </Text>
          </View>
          <Button 
            mode="contained" 
            onPress={handleCheckout}
            loading={loading}
            disabled={loading}
            style={{ paddingVertical: 4 }}
          >
            {loading ? 'Procesando...' : 'Pagar Carrito'}
          </Button>
        </View>
      )}
      
      <Snackbar
        visible={snackbarVisible}
        onDismiss={() => setSnackbarVisible(false)}
        duration={3000}
      >
        {snackbarMessage}
      </Snackbar>
    </View>
  );
};

export default CartScreen;
