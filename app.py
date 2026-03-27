import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="Vluksm3026*",  # Tu contraseña aquí
            database="tienda"
        )
    except Error as e:
        print(f"\n❌ Error de conexión: {e}")
        return None

# --- FUNCIONES CRUD ---

def crear():
    nombre = input("Nombre del producto: ")
    try:
        precio = float(input("Precio: "))
        stock = int(input("Cantidad en stock: "))
        conn = conectar()
        if conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)", (nombre, precio, stock))
            conn.commit()
            print("✅ Producto guardado con éxito.")
            conn.close()
    except ValueError:
        print("❌ Error: Precio y Stock deben ser números.")

def leer():
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM productos")
        filas = cursor.fetchall()
        print("\n" + "="*40)
        print(f"{'ID':<5} | {'NOMBRE':<20} | {'PRECIO':<10} | {'STOCK'}")
        print("-" * 40)
        for f in filas:
            print(f"{f[0]:<5} | {f[1]:<20} | ${f[2]:<9} | {f[3]}")
        print("="*40)
        conn.close()

def actualizar():
    leer()
    try:
        id_prod = int(input("\nID del producto a modificar: "))
        nuevo_precio = float(input("Nuevo precio: "))
        conn = conectar()
        if conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE productos SET precio = %s WHERE id = %s", (nuevo_precio, id_prod))
            conn.commit()
            if cursor.rowcount > 0:
                print("🔄 Precio actualizado.")
            else:
                print("⚠️ No se encontró ese ID.")
            conn.close()
    except ValueError:
        print("❌ Entrada inválida.")

def borrar():
    leer()
    try:
        id_prod = int(input("\nID del producto a eliminar: "))
        conn = conectar()
        if conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM productos WHERE id = %s", (id_prod,))
            conn.commit()
            if cursor.rowcount > 0:
                print("🗑️ Producto eliminado.")
            else:
                print("⚠️ No se encontró ese ID.")
            conn.close()
    except ValueError:
        print("❌ ID debe ser un número.")

# --- MENÚ PRINCIPAL ---

def menu():
    while True:
        print("\n--- GESTIÓN DE TIENDA ---")
        print("1. Ver productos (READ)")
        print("2. Agregar producto (CREATE)")
        print("3. Actualizar precio (UPDATE)")
        print("4. Eliminar producto (DELETE)")
        print("5. Salir")
        
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            leer()
        elif opcion == "2":
            crear()
        elif opcion == "3":
            actualizar()
        elif opcion == "4":
            borrar()
        elif opcion == "5":
            print("👋 ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida.")

if __name__ == "__main__":
    menu()