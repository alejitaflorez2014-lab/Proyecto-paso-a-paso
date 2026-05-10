# Mejoras propuestas para los estudiantes

Este proyecto esta listo para ejecutar, pero tambien esta disenado para ser mejorado.

## Mejora 1. Agregar otro producto

Agregar el registro de otro producto rural, por ejemplo:

- Yuca.
- Cafe.
- Huevos.
- Panela.
- Frijol.

Preguntas guia:

- Que nueva variable necesitas?
- Donde debes pedir el dato?
- Donde debes acumular el total?
- Como calcularias el promedio?

## Mejora 2. Guardar reporte en archivo de texto

Crear un archivo llamado:

```text
reporte_produccion.txt
```

Ese archivo debe guardar:

- Total de leche.
- Promedio de leche.
- Total de maiz.
- Promedio de maiz.
- Alertas.

## Mejora 3. Crear un menu

Agregar un menu como este:

```text
1. Registrar produccion
2. Ver instrucciones
3. Salir
```

Esto permite practicar condicionales y ciclos.

## Mejora 4. Mostrar mayor y menor produccion

El programa podria guardar la produccion de cada dia en listas y luego mostrar:

- Dia con mayor produccion de leche.
- Dia con menor produccion de leche.
- Dia con mayor cosecha de maiz.
- Dia con menor cosecha de maiz.

## Mejora 5. Personalizar alertas

Permitir que el usuario escriba el valor minimo esperado.

Ejemplo:

```text
Ingrese el minimo esperado de leche por dia: 8
Ingrese el minimo esperado de maiz por dia: 20
```

## Mejora 6. Mejorar mensajes para usuarios con baja alfabetizacion digital

Los mensajes pueden ser mas claros y directos.

Ejemplo:

En lugar de:

```text
Ingrese dato:
```

Usar:

```text
Escriba cuantos litros de leche se produjeron hoy. Use solo numeros.
```

## Mejora 7. Crear una version con interfaz grafica

Para estudiantes avanzados, se puede crear una interfaz con Tkinter.

## Entrega de la mejora

El estudiante debe explicar:

1. Que mejora eligio.
2. Por que esa mejora es util.
3. Que archivo modifico.
4. Que prueba realizo para verificarla.

## Mejora ya implementada en esta version

El programa ya incluye estas mejoras:

- Validacion para evitar valores negativos.
- Pedir solo numeros enteros para la cantidad de dias.
- Permitir configurar el minimo esperado de leche y maiz.
- Guardar el reporte final en `reporte_produccion.txt`.
