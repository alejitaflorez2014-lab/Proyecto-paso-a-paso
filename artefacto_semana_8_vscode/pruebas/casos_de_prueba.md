# Casos de prueba del proyecto

Los casos de prueba permiten verificar si el programa funciona correctamente.

## Caso de prueba 1: produccion normal

### Datos de entrada

Cantidad de dias: 3
Minimo esperado de leche por dia: 8
Minimo esperado de maiz por dia: 20

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 10 | 30 |
| 2 | 8 | 20 |
| 3 | 6 | 15 |

### Resultado esperado

- Total leche: 24
- Promedio leche: 8
- Total maiz: 65
- Promedio maiz: 21.666...
- Leche adecuada o en limite.
- Maiz adecuado.
- Se guarda `reporte_produccion.txt`.

### Resultado obtenido por el estudiante

Total leche: 24
Promedio leche: 8
Total maiz: 65
Promedio maiz: 21.6667
Alerta de leche: no se activa.
Alerta de maiz: no se activa.
Archivo generado: reporte_produccion.txt

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 2: produccion baja

### Datos de entrada

Cantidad de dias: 2
Minimo esperado de leche por dia: 8
Minimo esperado de maiz por dia: 20

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 4 | 10 |
| 2 | 5 | 15 |

### Resultado esperado

- Total leche: 9
- Promedio leche: 4.5
- Total maiz: 25
- Promedio maiz: 12.5
- Debe mostrar alerta de baja produccion de leche.
- Debe mostrar alerta de baja produccion de maiz.
- Se guarda `reporte_produccion.txt`.

### Resultado obtenido por el estudiante

Total leche: 9
Promedio leche: 4.5
Total maiz: 25
Promedio maiz: 12.5
Alerta de leche: activa.
Alerta de maiz: activa.
Archivo generado: reporte_produccion.txt

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 3: dato negativo

### Datos de entrada

Cantidad de dias: 1
Minimo esperado de leche por dia: 8
Minimo esperado de maiz por dia: 20

Ingresar un valor negativo, por ejemplo:

```text
Leche: -5
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir el dato nuevamente.

### Resultado obtenido por el estudiante

El programa mostro el mensaje de error y volvio a pedir la produccion de leche hasta recibir un numero valido.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 4: texto en lugar de numero

### Datos de entrada

Cuando el programa pida un numero, escribir texto:

```text
Leche: abc
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir nuevamente el dato.

### Resultado obtenido por el estudiante

El programa mostro el mensaje de error y solicito de nuevo la entrada.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Conclusiones de las pruebas

Aprendi que la validacion de entradas evita errores, que los resultados deben coincidir con los calculos manuales y que el programa ahora deja una evidencia escrita en un archivo de texto.


