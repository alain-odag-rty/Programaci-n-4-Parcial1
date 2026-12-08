
import sqlite3


# Clase principal
class Inventario:

    def __init__(self):
        # Crear conexión con SQLite
        self.conexion = sqlite3.connect("baseparcial1.db")

        # Crear tabla si no existe
        self.crear_tabla()

    def crear_tabla(self):

        consulta = """
        CREATE TABLE IF NOT EXISTS articulos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            cantidad REAL NOT NULL,
            precio REAL NOT NULL,
            descripcion TEXT NOT NULL,
            total REAL NOT NULL
        )
        """

        self.conexion.execute(consulta)
        self.conexion.commit()

    # Registrar un nuevo artículo
    def agregar_articulo(self, nombre, categoria, cantidad, precio, descripcion):

        try:
            total = cantidad * precio

            consulta = """
            INSERT INTO articulos
            (nombre, categoria, cantidad, precio, descripcion, total)
            VALUES (?, ?, ?, ?, ?, ?)
            """

            cursor = self.conexion.execute(
                consulta,
                (nombre, categoria, cantidad, precio, descripcion, total)
            )

            self.conexion.commit()

            print("\nArtículo agregado correctamente.")
            print("ID asignado:", cursor.lastrowid)
            print("Costo total:", round(total, 2))
            input("\nPresiona Enter para regresar al menú")

        except sqlite3.Error as e:
            print("Error al agregar el artículo:", e)

    # Listar todos los artículos
    def listar_articulos(self):

        print("\nLista de artículos registrados\n")

        try:
            consulta = "SELECT * FROM articulos ORDER BY id"

            articulos = self.conexion.execute(consulta).fetchall()

            if not articulos:
                print("No hay artículos registrados.")
                return

            print(
                f"{'ID':<5} {'Nombre':<20} {'Categoría':<15} "
                f"{'Cantidad':<10} {'Precio':<12} {'Total':<12}"
            )
            print("-" * 85)

            for articulo in articulos:

                print(
                    f"{articulo[0]:<5} "
                    f"{articulo[1]:<20} "
                    f"{articulo[2]:<15} "
                    f"{articulo[3]:<10.2f} "
                    f"{articulo[4]:<12.2f} "
                    f"{articulo[6]:<12.2f}"
                )

                print("Descripción:", articulo[5])
                print("-" * 85)
            input("\nPresiona Enter para regresar al menú")

        except sqlite3.Error as e:
            print("Error al listar los artículos:", e)

    # Buscar artículos por nombre o categoría
    def buscar_articulos(self, termino):

        print("\nResultados de búsqueda\n")

        try:
            consulta = """
            SELECT * FROM articulos
            WHERE nombre LIKE ? OR categoria LIKE ?
            ORDER BY id
            """

            parametro = f"%{termino}%"

            articulos = self.conexion.execute(
                consulta,
                (parametro, parametro)
            ).fetchall()

            if not articulos:
                print("No se encontraron artículos.")
                return

            for articulo in articulos:

                print("ID:", articulo[0])
                print("Nombre:", articulo[1])
                print("Categoría:", articulo[2])
                print("Cantidad:", articulo[3])
                print("Precio unitario:", articulo[4])
                print("Descripción:", articulo[5])
                print("Costo total:", articulo[6])
                print("---------------------------------------")
            input("\nPresiona Enter para regresar al menú")

        except sqlite3.Error as e:
            print("Error al buscar artículos:", e)

    # Obtener un artículo por ID
    def obtener_articulo(self, id_articulo):

        try:
            consulta = "SELECT * FROM articulos WHERE id = ?"

            articulo = self.conexion.execute(
                consulta, (id_articulo,)
            ).fetchone()

            return articulo

        except sqlite3.Error as e:
            print("Error al obtener el artículo:", e)
            return None

    # Actualizar un artículo
    def actualizar_articulo(
        self, id_articulo, nombre, categoria,
        cantidad, precio, descripcion
    ):

        try:
            total = cantidad * precio

            consulta = """
            UPDATE articulos
            SET nombre = ?,
                categoria = ?,
                cantidad = ?,
                precio = ?,
                descripcion = ?,
                total = ?
            WHERE id = ?
            """

            cursor = self.conexion.execute(
                consulta,
                (
                    nombre, categoria, cantidad,
                    precio, descripcion, total, id_articulo
                )
            )

            self.conexion.commit()

            if cursor.rowcount == 0:
                print("No existe un artículo con ese ID.")
                return

            print("Artículo actualizado correctamente.")
            input("\nPresiona Enter para regresar al menú")

        except sqlite3.Error as e:
            print("Error al actualizar el artículo:", e)

    # Eliminar un artículo
    def eliminar_articulo(self, id_articulo):

        try:
            consulta = "DELETE FROM articulos WHERE id = ?"

            cursor = self.conexion.execute(
                consulta, (id_articulo,)
            )

            self.conexion.commit()

            if cursor.rowcount == 0:
                print("No existe un artículo con ese ID.")
                return

            print("Artículo eliminado correctamente.")
            input("\nPresiona Enter para regresar al menú")

        except sqlite3.Error as e:
            print("Error al eliminar el artículo:", e)

    # Cerrar conexión
    def cerrar(self):
        self.conexion.close()


# Mostrar menú
def mostrar_menu():

    print("\n       Menú Inventario     ")
    print("1. Registrar nuevo artículo")
    print("2. Actualizar artículo")
    print("3. Eliminar artículo")
    print("4. Listar todos los artículos")
    print("5. Buscar artículos")
    print("6. Salir")


# Solicitar números y validar
def solicitar_numero(mensaje):

    while True:

        try:
            valor = float(input(mensaje).strip().replace(",", "."))

            if valor < 0:
                print("El valor no puede ser negativo.")
                continue

            return valor

        except ValueError:
            print("Ingrese un número válido.")


# Registrar artículo
def agregar_articulo(inventario):

    print("\nDatos del artículo")

    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    descripcion = input("Descripción: ").strip()

    if nombre == "" or categoria == "" or descripcion == "":
        print("Todos los campos son obligatorios.")
        return

    cantidad = solicitar_numero("Cantidad: ")
    precio = solicitar_numero("Precio unitario: ")

    inventario.agregar_articulo(
        nombre, categoria, cantidad, precio, descripcion
    )


# Actualizar artículo
def actualizar_articulo(inventario):

    print("\nActualizar artículo")

    id_articulo = input("ID del artículo: ").strip()

    if not id_articulo.isdigit():
        print("Ingrese un ID válido.")
        return

    articulo = inventario.obtener_articulo(id_articulo)

    if articulo is None:
        print("No existe ese artículo.")
        return

    print("\nDatos actuales:")
    print("Nombre:", articulo[1])
    print("Categoría:", articulo[2])
    print("Cantidad:", articulo[3])
    print("Precio:", articulo[4])
    print("Descripción:", articulo[5])

    print("\nPresione ENTER para mantener el dato actual.")

    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()
    cantidad = input("Nueva cantidad: ").strip()
    precio = input("Nuevo precio: ").strip()
    descripcion = input("Nueva descripción: ").strip()

    if nombre == "":
        nombre = articulo[1]

    if categoria == "":
        categoria = articulo[2]

    if descripcion == "":
        descripcion = articulo[5]

    try:

        if cantidad == "":
            cantidad = articulo[3]
        else:
            cantidad = float(cantidad.replace(",", "."))

        if precio == "":
            precio = articulo[4]
        else:
            precio = float(precio.replace(",", "."))

        if cantidad < 0 or precio < 0:
            print("La cantidad y el precio no pueden ser negativos.")
            return

    except ValueError:
        print("Ingrese valores numéricos válidos.")
        return

    inventario.actualizar_articulo(
        id_articulo,
        nombre,
        categoria,
        cantidad,
        precio,
        descripcion
    )


# Eliminar artículo
def eliminar_articulo(inventario):

    print("\nEliminar artículo")

    id_articulo = input("ID del artículo: ").strip()

    if not id_articulo.isdigit():
        print("Ingrese un ID válido.")
        return

    articulo = inventario.obtener_articulo(id_articulo)

    if articulo is None:
        print("No existe un artículo con ese ID.")
        return

    print("\nArtículo seleccionado:", articulo[1])

    confirmacion = input(
        "¿Está seguro de eliminarlo? (s/n): "
    ).strip().lower()

    if confirmacion == "s":
        inventario.eliminar_articulo(id_articulo)
    else:
        print("No se eliminó el artículo.")


# Buscar artículos
def buscar_articulos(inventario):

    print("\nBuscar artículos")

    termino = input(
        "Ingrese el nombre o categoría: "
    ).strip()

    if termino == "":
        print("Debe ingresar un término de búsqueda.")
        return

    inventario.buscar_articulos(termino)



# Programa principal
def main():

    inventario = None

    try:

        inventario = Inventario()

        print("Conexión con SQLite establecida.")
        print("Base de datos: baseparcial1.db")

        while True:

            mostrar_menu()

            opcion = input(
                "\nSeleccione una opción: "
            ).strip()

            if opcion == "1":
                agregar_articulo(inventario)

            elif opcion == "2":
                actualizar_articulo(inventario)

            elif opcion == "3":
                eliminar_articulo(inventario)

            elif opcion == "4":
                inventario.listar_articulos()

            elif opcion == "5":
                buscar_articulos(inventario)

            elif opcion == "6":
                print("\nGracias por utilizar el sistema.")
                break

            else:
                print("Opción inválida. Intente nuevamente.")

    except KeyboardInterrupt:
        print("\nPrograma interrumpido.")

    except sqlite3.Error as e:
        print("\nError en SQLite:", e)

    finally:

        if inventario is not None:
            inventario.cerrar()

        print("Conexión con la base de datos cerrada.")


if __name__ == "__main__":
    main()

