import { MD3LightTheme as PaperDefaultTheme, MD3Theme } from 'react-native-paper';

// Vibrant e-commerce palette: energetic orange primary, clean surfaces, dark text
export const theme: MD3Theme = {
  ...PaperDefaultTheme,
  colors: {
    ...PaperDefaultTheme.colors,
    primary: '#FF6B00', // Orange
    primaryContainer: '#FFE1CC',
    secondary: '#1363DF', // Accent blue
    secondaryContainer: '#D6E8FF',
    tertiary: '#FFD166',
    background: '#FFF9F5',
    surface: '#FFFFFF',
    surfaceVariant: '#F2F2F2',
    onPrimary: '#FFFFFF',
    onSecondary: '#FFFFFF',
    onTertiary: '#332F2E',
    onSurface: '#1F2937',
    onSurfaceVariant: '#4B5563',
    outline: '#D1D5DB',
    error: '#E11D48',
  },
};
