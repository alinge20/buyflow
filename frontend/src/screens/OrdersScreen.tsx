import React, { useEffect, useState } from 'react';
import { FlatList, View, RefreshControl } from 'react-native';
import { Card, Text, useTheme, Chip, Divider } from 'react-native-paper';
import { formatCOP } from '@/utils/format';

import api from '@/services/api';

interface OrderItem {
  id: number;
  product: {
    id: number;
    name: string;
    price: string;
  };
  quantity: number;
  price: number;
}

interface Order {
  id: number;
  status: string;
  total: number;
  created_at: string;
  shipping_address?: string;
  items?: OrderItem[];
}

const OrdersScreen: React.FC = () => {
  const [orders, setOrders] = useState<Order[]>([]);
  const [refreshing, setRefreshing] = useState(false);

  const loadOrders = async () => {
    try {
      const response = await api.get('/pedidos');
      setOrders(response.data || []);
    } catch (error) {
      console.error('Error loading orders:', error);
      setOrders([]);
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await loadOrders();
    setRefreshing(false);
  };

  useEffect(() => {
    loadOrders();
  }, []);

  const getStatusColor = (status: string) => {
    switch (status?.toLowerCase()) {
      case 'pending':
        return '#FF9800';
      case 'confirmed':
        return '#4CAF50';
      case 'shipped':
        return '#2196F3';
      case 'delivered':
        return '#8BC34A';
      case 'cancelled':
        return '#F44336';
      default:
        return '#757575';
    }
  };

  const getStatusText = (status: string) => {
    switch (status?.toLowerCase()) {
      case 'pending':
        return 'Pendiente';
      case 'confirmed':
        return 'Confirmado';
      case 'shipped':
        return 'Enviado';
      case 'delivered':
        return 'Entregado';
      case 'cancelled':
        return 'Cancelado';
      default:
        return status || 'Desconocido';
    }
  };

  const formatDate = (dateString: string) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    } catch {
      return dateString;
    }
  };

  const theme = useTheme();
  
  return (
    <FlatList
      data={orders}
      keyExtractor={(item) => item.id.toString()}
      contentContainerStyle={{ padding: 16 }}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
      }
      renderItem={({ item }) => (
        <Card style={{ 
          marginBottom: 16, 
          borderLeftWidth: 4, 
          borderLeftColor: getStatusColor(item.status) 
        }}>
          <Card.Content>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
              <Text variant="titleMedium" style={{ fontWeight: 'bold' }}>
                Pedido #{item.id}
              </Text>
              <Chip 
                style={{ backgroundColor: getStatusColor(item.status) + '20' }}
                textStyle={{ color: getStatusColor(item.status), fontWeight: 'bold' }}
              >
                {getStatusText(item.status)}
              </Chip>
            </View>
            
            <Text variant="bodyMedium" style={{ color: theme.colors.onSurfaceVariant, marginBottom: 8 }}>
              Fecha: {formatDate(item.created_at)}
            </Text>
            
            {item.shipping_address && (
              <Text variant="bodyMedium" style={{ color: theme.colors.onSurfaceVariant, marginBottom: 8 }}>
                Dirección: {item.shipping_address}
              </Text>
            )}
            
            <Divider style={{ marginVertical: 8 }} />
            
            {item.items && item.items.length > 0 && (
              <View style={{ marginBottom: 8 }}>
                <Text variant="bodySmall" style={{ color: theme.colors.onSurfaceVariant, marginBottom: 4 }}>
                  Productos:
                </Text>
                {item.items.map((orderItem) => (
                  <View key={`${item.id}-${orderItem.id}`} style={{ flexDirection: 'row', justifyContent: 'space-between', marginBottom: 2 }}>
                    <Text variant="bodySmall">
                      {orderItem.quantity}x {orderItem.product.name}
                    </Text>
                    <Text variant="bodySmall">{formatCOP(orderItem.price * orderItem.quantity)}</Text>
                  </View>
                ))}
              </View>
            )}
            
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }}>
              <Text variant="titleMedium" style={{ color: theme.colors.onSurfaceVariant }}>
                Total:
              </Text>
              <Text variant="titleLarge" style={{ fontWeight: 'bold', color: theme.colors.primary }}>
                {formatCOP(item.total || 0)}
              </Text>
            </View>
          </Card.Content>
        </Card>
      )}
      ListEmptyComponent={
        <View style={{ alignItems: 'center', padding: 32 }}>
          <Text variant="headlineSmall" style={{ color: theme.colors.onSurfaceVariant }}>
            No hay pedidos
          </Text>
          <Text style={{ marginTop: 8, textAlign: 'center', color: theme.colors.onSurfaceVariant }}>
            Tus pedidos aparecerán aquí después de completar una compra
          </Text>
        </View>
      }
    />
  );
};

export default OrdersScreen;
