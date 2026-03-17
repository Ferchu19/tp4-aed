# 📦 Sistema de Gestión de Envíos Postales — TP4

> Trabajo Práctico N°4 — Algoritmos y Estructuras de Datos (2024)  
> Carrera: Ingeniería en Sistemas  

---

## 📋 Descripción

Sistema de gestión de envíos postales desarrollado en Python como parte del TP4 de la materia **Algoritmos y Estructuras de Datos**. El programa permite administrar registros de envíos almacenados en un **archivo binario**, generado a partir de un archivo CSV de entrada con 100.000 registros. Incluye funcionalidades de búsqueda, estadísticas y ordenamiento.

Este trabajo es la versión 4.0 de un sistema incremental que fue evolucionando a lo largo de la cursada, incorporando en esta entrega el manejo de archivos binarios con `pickle`, matrices de conteo y el algoritmo de ordenamiento **Shell Sort**.

---

## 🗂️ Estructura del proyecto

```
📁 tp4-aed/
├── principal.py       # Menú principal y punto de entrada del programa
├── manejador.py       # Creación del archivo binario y carga manual de registros
├── algoritmos.py      # Todos los procesos de consulta, estadística y ordenamiento
├── utilidades.py      # Funciones auxiliares: detección de país por CP y validación de dirección
├── envio.py           # Definición de la clase Envio
├── envios-tp4.csv     # Archivo de entrada con los datos (100.000 registros)
└── envios_bin.dat     # Archivo binario generado por el programa (se crea al ejecutar opción 1)
```

---

## ⚙️ Funcionalidades del menú

| Opción | Descripción |
|--------|-------------|
| `1` | Crear el archivo binario desde el CSV de entrada |
| `2` | Cargar un envío manualmente con validaciones |
| `3` | Listar todos los envíos del archivo binario |
| `4` | Buscar registros por código postal |
| `5` | Buscar un registro por dirección |
| `6` | Mostrar cantidad de envíos por combinación tipo/forma de pago (matriz de conteo) |
| `7` | Mostrar totales por tipo de envío y por forma de pago |
| `8` | Listar envíos con importe mayor al promedio, ordenados por CP con Shell Sort |
| `0` | Salir |

---

## 🧱 Clase `Envio`

Cada registro almacenado en el archivo binario es un objeto de la clase `Envio`, con los siguientes atributos:

- `cp` — Código postal del destino
- `direccion` — Dirección física del destino
- `tipo_envio` — Tipo de envío (entero entre 0 y 6)
- `forma_pago` — Forma de pago (1: efectivo / 2: tarjeta de crédito)
- `pais` — País inferido a partir del formato del código postal

---

## 🌎 Detección de país por código postal

La función `pais()` en `utilidades.py` determina el país de destino analizando el formato del código postal:

| País | Formato del CP |
|------|----------------|
| Argentina | `LNNNNLLL` (ej: `B1900ABC`) |
| Bolivia | `NNNN` |
| Brasil | `NNNNN-NNN` |
| Chile | `NNNNNNN` |
| Paraguay | `NNNNNN` |
| Uruguay | `NNNNN` |
| Otro | Cualquier otro formato |

---

## 💰 Cálculo de importes

Los precios base según tipo de envío son:

| Tipo | Monto base |
|------|-----------|
| 0 | $1.100 |
| 1 | $1.800 |
| 2 | $2.450 |
| 3 | $8.300 |
| 4 | $10.900 |
| 5 | $14.300 |
| 6 | $17.900 |

Se aplican recargos según el país de destino y un **10% de descuento** si la forma de pago es en efectivo (forma de pago `1`).

---

## 🔃 Algoritmo de ordenamiento: Shell Sort

La opción 8 genera un arreglo con los envíos cuyo importe supera el promedio (potencialmente ~50.000 registros sobre los 100.000 del CSV) y los ordena por código postal usando **Shell Sort**, implementado en `algoritmos.py`. Se eligió este algoritmo por su mejor rendimiento frente a métodos simples como burbuja o inserción cuando se trabaja con grandes volúmenes de datos.



---

## 📌 Notas

- El archivo `envios_bin.dat` no está incluido en el repositorio ya que se genera localmente al ejecutar la opción 1 del menú.
- Al elegir la opción 1 con un archivo binario ya existente, el programa solicita confirmación antes de sobreescribirlo.
- La opción 2 agrega registros al final del archivo binario sin eliminar los existentes. Si el archivo no existe, lo crea automáticamente.

---

## 👨‍💻 Autor

Desarrollado como trabajo práctico de la materia **Algoritmos y Estructuras de Datos** — 1° año de Ingeniería en Sistemas (2024).