export const formatCOP = (value: number): string => {
  try {
    return new Intl.NumberFormat('es-CO', {
      style: 'currency',
      currency: 'COP',
      maximumFractionDigits: 0,
    }).format(value);
  } catch {
    // Fallback simple formatting
    return `COP $${Math.round(value).toLocaleString('es-CO')}`;
  }
};
