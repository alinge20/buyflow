import React, { useState } from 'react';
import { View } from 'react-native';
import { Button, TextInput, Text, useTheme, Snackbar } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import api from '@/services/api';

const RegisterScreen: React.FC = () => {
  const theme = useTheme();
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [snack, setSnack] = useState<string | null>(null);
  const navigation = useNavigation<any>();

  const strongPw = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/;

  return (
    <View style={{ padding: 16, flex: 1, justifyContent: 'center', alignItems: 'center', backgroundColor: theme.colors.background }}>
      <View style={{ width: '100%', maxWidth: 420 }}>
        <Text variant="titleLarge" style={{ marginBottom: 16 }}>Crear cuenta</Text>
        <TextInput label="Nombre" value={name} onChangeText={setName} style={{ marginBottom: 12 }} />
        <TextInput label="Correo" value={email} onChangeText={setEmail} autoCapitalize="none" style={{ marginBottom: 12 }} />
        <TextInput label="Contraseña" value={password} onChangeText={setPassword} secureTextEntry style={{ marginBottom: 12 }} />
        <Button
          mode="contained"
          onPress={async () => {
            if (!name || !email || !password) {
              setSnack('Completa todos los campos');
              return;
            }
            if (!strongPw.test(password)) {
              setSnack('La contraseña debe tener 8+ caracteres con mayúsculas, minúsculas y números');
              return;
            }
            try {
              await api.post('/auth/register', { name, email, password });
              setSnack('Registro exitoso');
              // Navegar de vuelta al login tras registrar
              setTimeout(() => navigation.goBack(), 400);
            } catch (e: any) {
              setSnack(e?.response?.data?.detail || 'Error en registro');
            }
          }}
        >
          Registrarse
        </Button>
        <Button mode="text" style={{ marginTop: 8 }} onPress={() => navigation.goBack()}>
          Ya tengo cuenta
        </Button>
        <Text style={{ marginTop: 8, color: theme.colors.onSurfaceVariant }}>
          Debe contener 8+ caracteres con mayúsculas, minúsculas y números.
        </Text>
      </View>
      <Snackbar visible={!!snack} onDismiss={() => setSnack(null)} duration={3000}>
        {snack}
      </Snackbar>
    </View>
  );
};

export default RegisterScreen;
