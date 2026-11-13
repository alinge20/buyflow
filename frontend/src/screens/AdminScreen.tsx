import React from 'react';
import { ScrollView, View } from 'react-native';
import { Card, Text, useTheme } from 'react-native-paper';

const AdminScreen: React.FC = () => {
  const theme = useTheme();
  return (
    <ScrollView contentContainerStyle={{ padding: 16, alignItems: 'center' }} style={{ backgroundColor: theme.colors.background }}>
      <View style={{ width: '100%', maxWidth: 960 }}>
        <Text variant="headlineSmall" style={{ marginBottom: 16 }}>Panel administrador</Text>
        <Card style={{ marginBottom: 12, borderLeftWidth: 4, borderLeftColor: theme.colors.primary }}>
          <Card.Title title="Ventas" subtitle="$25,000" />
        </Card>
        <Card style={{ marginBottom: 12, borderLeftWidth: 4, borderLeftColor: theme.colors.secondary }}>
          <Card.Title title="Comisiones" subtitle="$1,200" />
        </Card>
        <Card style={{ marginBottom: 12, borderLeftWidth: 4, borderLeftColor: theme.colors.tertiary }}>
          <Card.Title title="Productos sin stock" subtitle="8" />
        </Card>
      </View>
    </ScrollView>
  );
};

export default AdminScreen;
