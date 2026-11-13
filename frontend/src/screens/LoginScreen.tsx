import React, { useState } from 'react';
import { View } from 'react-native';
import { Button, TextInput, Text, useTheme, Snackbar } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import api from '@/services/api';
import { useAuth } from '@/hooks/useAuth';

const LoginScreen: React.FC = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [snack, setSnack] = useState<string | null>(null);

  const theme = useTheme();
  const navigation = useNavigation<any>();
  const { login } = useAuth();
  return (
    <View style={{ padding: 16, flex: 1, justifyContent: 'center', alignItems: 'center', backgroundColor: theme.colors.background }}>
      <View style={{ width: '100%', maxWidth: 420 }}>
      <Text variant="titleLarge" style={{ marginBottom: 16 }}>Iniciar sesión</Text>
      <TextInput label="Correo" value={email} onChangeText={setEmail} autoCapitalize="none" style={{ marginBottom: 12 }} />
      <TextInput label="Contraseña" value={password} onChangeText={setPassword} secureTextEntry style={{ marginBottom: 12 }} />
      <Button
        mode="contained"
        onPress={async () => {
          if (!email || !password) {
            setSnack('Completa correo y contraseña');
            return;
          }
          try {
            const res = await api.post('/auth/login', { email, password });
            const token = res.data?.access_token;
            if (token) {
              login(token);
              setSnack('Inicio de sesión exitoso');
            } else {
              setSnack('No se recibió token');
            }
          } catch (e: any) {
            setSnack(e?.response?.data?.detail || 'Error de autenticación');
          }
        }}
      >
        Ingresar
      </Button>
      <Button
        mode="text"
        style={{ marginTop: 8 }}
        onPress={() => navigation.navigate('Register')}
      >
        Crear cuenta
      </Button>
      </View>
      <Snackbar visible={!!snack} onDismiss={() => setSnack(null)} duration={3000}>
        {snack}
      </Snackbar>
    </View>
  );
};

export default LoginScreen;
