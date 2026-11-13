import React from 'react';
import { Image, ImageProps, View } from 'react-native';
import { Text, useTheme } from 'react-native-paper';

type Props = ImageProps & { fallbackHeight?: number };

export const ImageWithFallback: React.FC<Props> = ({ source, style, fallbackHeight = 160, ...rest }) => {
  const [error, setError] = React.useState(false);
  const theme = useTheme();
  if (error) {
    return (
      <View style={[{ height: fallbackHeight, alignItems: 'center', justifyContent: 'center', backgroundColor: theme.colors.surfaceVariant }, style]}> 
        <Text style={{ color: theme.colors.onSurfaceVariant }}>Imagen no disponible</Text>
      </View>
    );
  }
  return (
    <Image
      source={source}
      onError={() => setError(true)}
      style={style}
      {...rest}
    />
  );
};

export default ImageWithFallback;
