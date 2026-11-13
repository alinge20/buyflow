import React from 'react';
import { View } from 'react-native';
import { Button, Text, TextInput, useTheme } from 'react-native-paper';

const CheckoutScreen: React.FC = () => {
  const theme = useTheme();
  return (
    <View style={{ padding: 16, backgroundColor: theme.colors.background, alignItems: 'center' }}>
      <View style={{ width: '100%', maxWidth: 640 }}>
        <Text variant="titleLarge" style={{ marginBottom: 16 }}>Checkout</Text>
        <TextInput label="Dirección de envío" style={{ marginBottom: 12 }} />
        <TextInput label="Método de pago" style={{ marginBottom: 12 }} />
        <Button mode="contained">Confirmar pedido</Button>
      </View>
    </View>
  );
};

export default CheckoutScreen;
