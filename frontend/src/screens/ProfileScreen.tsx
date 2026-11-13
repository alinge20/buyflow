import React, { useEffect, useState } from 'react';
import { View } from 'react-native';
import { Button, Text, useTheme } from 'react-native-paper';
import { useAuth } from '@/hooks/useAuth';
import api from '@/services/api';

const ProfileScreen: React.FC = () => {
  const theme = useTheme();
  const { logout } = useAuth();
  const [me, setMe] = useState<{ name: string; email: string; role: string } | null>(null);

  useEffect(() => {
    const load = async () => {
      try {
        const r = await api.get('/usuarios/me');
        setMe(r.data);
      } catch {
        // ignore
      }
    };
    load();
  }, []);
  return (
    <View style={{ padding: 16, backgroundColor: theme.colors.background, alignItems: 'center' }}>
      <View style={{ width: '100%', maxWidth: 640 }}>
        <Text variant="titleLarge" style={{ marginBottom: 16 }}>Perfil</Text>
        {me && (
          <>
            <Text>Nombre: {me.name}</Text>
            <Text>Correo: {me.email}</Text>
            <Text>Rol: {me.role}</Text>
          </>
        )}
        <Text style={{ marginTop: 8 }}>Plan actual: Premium</Text>
  <Button style={{ marginTop: 16 }} mode="outlined" onPress={logout}>Cerrar sesión</Button>
      </View>
    </View>
  );
};

export default ProfileScreen;
