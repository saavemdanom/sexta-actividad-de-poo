# sexta-actividad-de-poo
# Agenda de contactos 

Actividad 6 de **Programación Orientada a Objetos 2026-2S**, Universidad Nacional de Colombia.
Docente: Walter Hugo Arboleda Mazo.

## Descripción

Aplicación de escritorio con interfaz gráfica (Tkinter) que gestiona una agenda de contactos.
Los datos se guardan en un archivo de texto (`contactos.txt`), un contacto por línea, con el
formato `nombre;teléfono;correo`. El formulario tiene cuatro botones que implementan las
operaciones CRUD:

| Botón | Operación | Qué hace |
|-------|-----------|----------|
| Create (Crear) | Create | Valida los datos y agrega un contacto nuevo al archivo |
| Read (Leer) | Read | Muestra todos los contactos; si hay texto en el formulario, filtra por nombre, teléfono o correo |
| Update (Actualizar) | Update | Modifica el contacto seleccionado en la tabla y reescribe el archivo |
| Delete (Eliminar) | Delete | Elimina el contacto seleccionado, con confirmación |

## Requisitos

- Python 3.8 o superior
- Tkinter 

No requiere instalar librerías externas.

## Cómo ejecutarla

```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
cd REPOSITORIO
python agenda.py
```

El archivo `contactos.txt` se crea automáticamente junto a `agenda.py` la primera vez.

## Uso

1. **Crear:** escriba nombre, teléfono y correo, y pulse *Create*.
2. **Leer:** pulse *Read* para ver todos, o escriba parte de un nombre y pulse *Read* para buscar.
3. **Actualizar:** seleccione un contacto en la tabla, modifique los datos en el formulario y pulse *Update*.
4. **Eliminar:** seleccione un contacto en la tabla y pulse *Delete*; confirme en el cuadro de diálogo.

## Validaciones

- El nombre es obligatorio y no puede repetirse.
- El teléfono debe tener entre 7 y 15 dígitos (puede iniciar con `+`).
- El correo debe tener un formato válido.
- Ningún campo puede contener el carácter `;`.

## Estructura del código

- `Contacto`: modelo con nombre, teléfono y correo, y su validación.
- `RepositorioContactos`: lee y escribe el archivo de texto (crear, leer, buscar, actualizar, eliminar).
- `VentanaAgenda`: interfaz gráfica que usa el repositorio.

## Diagramas

Los diagramas de clases y de casos de uso están en la carpeta `diagramas/`.

## Autor

Santiago avendaño marin - Universidad Nacional de Colombia, sede Medellín.
