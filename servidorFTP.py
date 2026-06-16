import ftplib
import os

def mostrar_menu():
    print("\n" + "="*30)
    print("      CLIENTE FTP UBUNTU")
    print("="*30)
    print("1. Listar archivos")
    print("2. Subir archivos")
    print("3. Descargar archivos")
    print("4. Salir del Programa")
    print("="*30)
    return input("Selecciona una opcion (1-4): ")

def listar_archivos(ftp):
    print("\n--- Directorio Actual en el Servidor ---")
    try:
        # ftp.dir() es mas robusto y muestra detalles completos como ls -l
        ftp.dir()
    except Exception as e:
        print(f"Error al intentar listar los archivos: {e}")

def subir_archivo(ftp):
    print("\n--- Subir Archivo ---")
    ruta_local = input("Introduce la ruta local del archivo (ej. documento.txt o C:/ruta/doc.txt): ")
    
    if not os.path.isfile(ruta_local):
        print("Error: El archivo especificado no existe en tu sistema local.")
        return
    
    # Extrae solo el nombre del archivo para guardarlo con ese nombre en el servidor
    nombre_archivo = os.path.basename(ruta_local)
    
    try:
        with open(ruta_local, 'rb') as archivo_local:
            print("Subiendo...")
            ftp.storbinary(f'STOR {nombre_archivo}', archivo_local)
        print(f"Exito! Archivo '{nombre_archivo}' subido correctamente al servidor.")
    except Exception as e:
        print(f"Error durante la subida: {e}")

def descargar_archivo(ftp):
    print("\n--- Descargar Archivo ---")
    nombre_remoto = input("Introduce el nombre exacto del archivo en el servidor: ")
    nombre_local = input("Introduce el nombre/ruta con el que deseas guardarlo (ej. descargado.txt): ")
    
    try:
        with open(nombre_local, 'wb') as archivo_local:
            print("Descargando...")
            ftp.retrbinary(f'RETR {nombre_remoto}', archivo_local.write)
        print(f"Exito! Archivo descargado y guardado como '{nombre_local}'.")
    except Exception as e:
        print(f"Error durante la descarga. Verifica que el archivo '{nombre_remoto}' exista: {e}")

def main():
    # 1. Credenciales de acceso
    print("\n--- Credenciales del Servidor FTP ---")
    servidor = input("Direccion IP o dominio del servidor Ubuntu: ")
    usuario = input("Usuario FTP: ")
    contrasena = input("Contrasena FTP: ")

    # 2. Conexion
    try:
        print(f"\nIntentando conectar a {servidor}...")
        ftp = ftplib.FTP(servidor)
        ftp.login(user=usuario, passwd=contrasena)
        
        # Forzar el modo pasivo para evitar bloqueos del firewall en el canal de datos
        ftp.set_pasv(True)
        
        print("Conexion establecida correctamente.")
    except Exception as e:
        print(f"Error critico: No se pudo conectar al servidor FTP.\nDetalles: {e}")
        return

    # 3. Bucle principal del menu
    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            listar_archivos(ftp)
            input("\nPresiona Enter para continuar...")
        elif opcion == '2':
            subir_archivo(ftp)
            input("\nPresiona Enter para continuar...")
        elif opcion == '3':
            descargar_archivo(ftp)
            input("\nPresiona Enter para continuar...")
        elif opcion == '4':
            print("Cerrando conexion con el servidor...")
            try:
                ftp.quit()
            except:
                ftp.close()
            print("Hasta luego!")
            break
        else:
            print("Opcion invalida. Por favor ingresa un numero del 1 al 4.")
            input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()