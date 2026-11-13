import React from 'react';
import { View } from 'react-native';
import { Button, Text, useTheme } from 'react-native-paper';

const ProductDetailScreen: React.FC = () => {
  const theme = useTheme();
  return (
    <View style={{ padding: 16, backgroundColor: theme.colors.background, alignItems: 'center' }}>
      <View style={{ width: '100%', maxWidth: 720 }}>
        <Text variant="titleLarge">Detalle de producto</Text>
        <Text>Información detallada del producto seleccionado.</Text>
        <Button mode="contained" style={{ marginTop: 16 }}>Agregar al carrito</Button>
      </View>
    </View>
  );
};

export default ProductDetailScreen;
