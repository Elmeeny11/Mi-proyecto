"""Agenda de contactos con una lista de diccionarios."""


def buscar_contacto(agenda, nombre):
    """Devuelve el contacto con ese nombre, o None si no existe."""
    for contacto in agenda:
        if contacto["nombre"].lower() == nombre.lower():
            return contacto
    return None


def mostrar_contacto(contacto):
    """Muestra los datos de un contacto."""
    print(f"{contacto['nombre']} | Tel: {contacto['telefono']} "
          f"| Email: {contacto['email']}")


def agregar_contacto(agenda):
    """Pide los datos y agrega un contacto nuevo."""
    nombre = input("Nombre: ").strip()
    if nombre == "":
        print("Error: el nombre no puede quedar vacío.")
        return
    if buscar_contacto(agenda, nombre):
        print("Error: ese contacto ya existe.")
        return

    telefono = input("Teléfono: ").strip()
    while not (telefono.isdecimal() and 7 <= len(telefono) <= 15):
        telefono = input("Teléfono (solo de 7 a 15 números): ").strip()

    email = input("Email: ").strip()
    while "@" not in email or "." not in email:
        email = input("Email no válido, escríbelo otra vez: ").strip()

    agenda.append({"nombre": nombre, "telefono": telefono, "email": email})
    print("Contacto agregado.")


def eliminar_contacto(agenda):
    """Elimina un contacto por su nombre."""
    contacto = buscar_contacto(agenda, input("Nombre a eliminar: ").strip())
    if contacto:
        agenda.remove(contacto)
        print("Contacto eliminado.")
    else:
        print("No se encontró el contacto.")


def listar_contactos(agenda):
    """Muestra todos los contactos."""
    if not agenda:
        print("La agenda está vacía.")
    for contacto in agenda:
        mostrar_contacto(contacto)


def main():
    agenda = []
    while True:
        print("\n1. Agregar  2. Buscar  3. Eliminar  4. Listar  5. Salir")
        match input("Opción: ").strip():
            case "1":
                agregar_contacto(agenda)
            case "2":
                nombre = input("Nombre a buscar: ").strip()
                contacto = buscar_contacto(agenda, nombre)
                if contacto:
                    mostrar_contacto(contacto)
                else:
                    print("No se encontró el contacto.")
            case "3":
                eliminar_contacto(agenda)
            case "4":
                listar_contactos(agenda)
            case "5":
                print("Hasta luego.")
                break
            case _:
                print("Error: opción no válida.")


if __name__ == "__main__":
    main()
