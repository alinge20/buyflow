import React, { createContext, useContext, useEffect, useState, useMemo } from 'react';
import api from '@/services/api';

type CartItem = {
  id: number;
  product: {
    id: number;
    name: string;
    price: number;
    image_url?: string;
  };
  quantity: number;
};

type CartContextType = {
  items: CartItem[];
  loading: boolean;
  addToCart: (product: any, quantity?: number) => Promise<void>;
  removeFromCart: (itemId: number) => Promise<void>;
  updateQuantity: (itemId: number, quantity: number) => Promise<void>;
  clearCart: () => Promise<void>;
  totalItems: number;
  refreshCart: () => Promise<void>;
};

const CartContext = createContext<CartContextType | undefined>(undefined);

export const CartProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [items, setItems] = useState<CartItem[]>([]);
  const [loading, setLoading] = useState(true);

  const refreshCart = async () => {
    try {
      setLoading(true);
      const response = await api.get('/carrito');
      setItems(response.data || []);
    } catch (error) {
      console.error('Error loading cart:', error);
      setItems([]);
    } finally {
      setLoading(false);
    }
  };

  const addToCart = async (product: any, quantity = 1) => {
    try {
      // Si recibe un producto completo, usar su ID, si no, asumir que es el productId
      const productId = typeof product === 'object' ? product.id : product;
      await api.post('/carrito/add', { product_id: productId, quantity });
      await refreshCart();
    } catch (error) {
      console.error('Error adding to cart:', error);
      throw error;
    }
  };

  const removeFromCart = async (itemId: number) => {
    try {
      await api.delete(`/carrito/${itemId}`);
      await refreshCart();
    } catch (error) {
      console.error('Error removing from cart:', error);
      throw error;
    }
  };

  const updateQuantity = async (itemId: number, quantity: number) => {
    try {
      // Encontrar el producto asociado al item
      const item = items.find(i => i.id === itemId);
      if (!item) {
        throw new Error('Item not found in cart');
      }
      
      await api.put(`/carrito/${itemId}`, { 
        product_id: item.product.id, 
        quantity 
      });
      await refreshCart();
    } catch (error) {
      console.error('Error updating quantity:', error);
      throw error;
    }
  };

  const clearCart = async () => {
    try {
      await api.delete('/carrito');
      setItems([]);
    } catch (error) {
      console.error('Error clearing cart:', error);
      throw error;
    }
  };

  useEffect(() => {
    refreshCart();
  }, []);

  const totalItems = items.reduce((sum, item) => sum + item.quantity, 0);

  const value = useMemo(() => ({
    items,
    loading,
    addToCart,
    removeFromCart,
    updateQuantity,
    clearCart,
    totalItems,
    refreshCart,
  }), [items, loading, totalItems]);

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
};

export const useCart = (): CartContextType => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within CartProvider');
  }
  return context;
};
