import React from 'react';
import { View, StyleSheet, Dimensions } from 'react-native';
import Svg, { Path, Defs, LinearGradient, Stop } from 'react-native-svg';

const { width, height } = Dimensions.get('window');

/**
 * WaveBackground - Un componente de diseño que envuelve la aplicación
 * proporcionando ondas fluidas en degradado superior e inferior.
 */
const WaveBackground = ({ children }) => {
  return (
    <View style={styles.container}>
      {/* Capa de Fondo SVG */}
      <View style={StyleSheet.absoluteFill}>
        <Svg
          height={height}
          width={width}
          viewBox="0 0 1440 800"
          preserveAspectRatio="none"
        >
          <Defs>
            {/* Gradiente Azul para la parte superior */}
            <LinearGradient id="blueGradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <Stop offset="0%" stopColor="#4facfe" stopOpacity="1" />
              <Stop offset="100%" stopColor="#00f2fe" stopOpacity="1" />
            </LinearGradient>

            {/* Gradiente Verde para la parte inferior */}
            <LinearGradient id="greenGradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <Stop offset="0%" stopColor="#43e97b" stopOpacity="1" />
              <Stop offset="100%" stopColor="#38f9d7" stopOpacity="1" />
            </LinearGradient>
          </Defs>

          {/* Onda Superior (Capa de Sombra/Papel superpuesta) */}
          <Path
            d="M0,0 L1440,0 L1440,140 C1100,300 850,70 720,140 C590,210 350,300 0,140 Z"
            fill="#000"
            fillOpacity="0.05"
          />
          {/* Onda Superior Principal */}
          <Path
            d="M0,0 L1440,0 L1440,130 C1100,290 850,60 720,130 C590,200 350,290 0,130 Z"
            fill="url(#blueGradient)"
          />

          {/* Onda Inferior (Capa de Sombra/Papel superpuesta) */}
          <Path
            d="M0,800 L1440,800 L1440,660 C1100,500 850,730 720,660 C590,590 350,500 0,660 Z"
            fill="#000"
            fillOpacity="0.05"
          />
          {/* Onda Inferior Principal */}
          <Path
            d="M0,800 L1440,800 L1440,670 C1100,510 850,740 720,670 C590,600 350,510 0,670 Z"
            fill="url(#greenGradient)"
          />
        </Svg>
      </View>

      {/* Capa de Contenido */}
      <View style={styles.content}>
        {children}
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFFFFF', // Fondo base blanco papel
  },
  content: {
    flex: 1,
    // Asegura que el contenido no quede oculto bajo las ondas si es necesario
    paddingTop: 40, 
    paddingBottom: 40,
  },
});

export default WaveBackground;