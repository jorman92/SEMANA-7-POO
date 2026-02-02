"""
================================================================================
TAREA SEMANA 7: Implementación de Constructores y Destructores en Python
================================================================================

Este programa demuestra el uso de:
    - Constructores (__init__): Inicialización de objetos
    - Destructores (__del__): Liberación de recursos

Arquitectura del proyecto:
    modelos/        → Clases que representan entidades (ConexionDB, ArchivoLog)
    servicios/      → Lógica del sistema (GestorConexiones, ServicioAuditoria)
    main.py         → Punto de entrada (este archivo)
Autor: Yorman Hurtado
Fecha: Semana 7 - POO
""" 

import datetime

from modelos.conexion_db import ConexionDB
from modelos.archivo_log import ArchivoLog
from servicios.gestor_conexiones import GestorConexiones
from servicios.servicio_auditoria import ServicioAuditoria


def separador(titulo: str) -> None:
    """Imprime un separador visual con título."""
    print("\n" + "=" * 70)
    print(f" {titulo}")
    print("=" * 70 + "\n")


def demo_constructor_basico():
    """
    DEMOSTRACIÓN 1: Constructor básico
    ----------------------------------
    Muestra cómo __init__ se ejecuta automáticamente al crear un objeto.
    """
    separador("DEMO 1: Constructor Básico (__init__)")

    print("Creando una conexión a base de datos...")
    print("El constructor __init__ se ejecutará automáticamente:\n")

    # Al crear el objeto, se ejecuta __init__
    conexion = ConexionDB(
        host="localhost",
        puerto=5432,
        usuario="admin",
        base_datos="mi_base_datos",
        password="secreto123"
    )

    # Usar el objeto
    print(f"Objeto creado: {conexion}")
    print(f"¿Está activa? {conexion.esta_activa()}")

    # La conexión sigue existiendo aquí
    return conexion  # Retornamos para que no se destruya aún


def demo_destructor_explicito():
    """
    DEMOSTRACIÓN 2: Destructor con 'del' explícito
    ----------------------------------------------
    Muestra cómo __del__ se ejecuta cuando usamos 'del objeto'.
    """
    separador("DEMO 2: Destructor Explícito (del objeto)")

    print("Creando una conexión temporal...")
    conexion = ConexionDB("192.168.1.100", 3306, "root", "test_db")

    print("Ejecutando algunas consultas...")
    conexion.ejecutar_consulta("SELECT * FROM usuarios")
    conexion.ejecutar_consulta("UPDATE usuarios SET activo = 1")

    print("\nAhora eliminaremos el objeto con 'del':")
    print("Esto ejecutará el destructor __del__ inmediatamente:\n")

    del conexion  # Aquí se ejecuta __del__

    print("El objeto ha sido eliminado y sus recursos liberados.")


def demo_destructor_scope():
    """
    DEMOSTRACIÓN 3: Destructor por salida de scope
    ----------------------------------------------
    Muestra cómo __del__ se ejecuta cuando el objeto sale del ámbito.
    """
    separador("DEMO 3: Destructor por Salida de Scope")

    def crear_conexion_temporal():
        """Función interna que crea una conexión local."""
        print("Entrando a la función interna...")
        conexion_local = ConexionDB("servidor.interno", 5432, "app_user", "produccion")
        conexion_local.ejecutar_consulta("SELECT COUNT(*) FROM ventas")
        print("Saliendo de la función interna...")
        print("(El destructor se ejecutará al salir del scope)\n")
        # Al terminar esta función, 'conexion_local' sale del scope

    print("Llamando a función que crea conexión local...")
    crear_conexion_temporal()
    print("La función ha terminado. El destructor ya se ejecutó.")


def demo_servicio_conexiones():
    """
    DEMOSTRACIÓN 4: Uso de servicios con modelos
    --------------------------------------------
    Muestra cómo los servicios gestionan la creación/destrucción de modelos.
    """
    separador("DEMO 4: Servicio GestorConexiones")

    # Crear el servicio
    gestor = GestorConexiones(max_conexiones=3)

    # Crear varias conexiones a través del servicio
    print("Creando conexiones a través del servicio...")
    gestor.crear_conexion("db1.server.com", 5432, "user1", "database1")
    gestor.crear_conexion("db2.server.com", 5432, "user2", "database2")

    # Mostrar estadísticas
    stats = gestor.obtener_estadisticas()
    print(f"\n[ESTADÍSTICAS]")
    print(f"   Total conexiones: {stats['total_conexiones']}")
    print(f"   Activas: {stats['conexiones_activas']}")
    print(f"   Espacios disponibles: {stats['espacios_disponibles']}")

    # Listar conexiones
    gestor.listar_conexiones()

    # Ejecutar consulta
    print("Ejecutando consulta a través del servicio...")
    gestor.ejecutar_en_conexion("SELECT * FROM productos WHERE stock > 0")

    print("\nCerrando todas las conexiones...")
    gestor.cerrar_todas()


def demo_archivo_log():
    """
    DEMOSTRACIÓN 5: Archivo de Log con recursos reales
    --------------------------------------------------
    Muestra el uso de constructor/destructor con archivos reales.
    """
    separador("DEMO 5: ArchivoLog (Recursos Reales)")

    print("Creando archivo de log...")
    log = ArchivoLog("logs/aplicacion.log", "DemoApp")

    print("Registrando eventos...")
    log.info("Sistema iniciado correctamente")
    log.info("Usuario admin conectado")
    log.warning("Uso de memoria al 80%")
    log.error("Error de conexión a servidor externo")
    log.info("Proceso completado")

    print(f"\nEstado del log: {log}")

    print("\nCerrando el archivo de log explícitamente...")
    log.cerrar()


def demo_servicio_auditoria():
    """
    DEMOSTRACIÓN 6: Servicio de Auditoría
    -------------------------------------
    Muestra cómo un servicio gestiona el ciclo de vida de un modelo.
    """
    separador("DEMO 6: ServicioAuditoria")

    print("Iniciando servicio de auditoría...")
    auditoria = ServicioAuditoria("logs/auditoria.log", "SistemaVentas")

    print("\nRegistrando acciones del sistema...")
    auditoria.registrar_accion("admin", "Inicio de sesión")
    auditoria.registrar_accion("admin", "Consulta de inventario")
    auditoria.registrar_conexion("192.168.1.50", "CONECTADO")
    auditoria.registrar_advertencia("Sesión por expirar en 5 minutos")
    auditoria.registrar_accion("admin", "Generación de reporte")
    auditoria.registrar_error("ModuloPagos", "Timeout en pasarela de pago")
    auditoria.registrar_accion("admin", "Cierre de sesión")

    print("\nCerrando servicio de auditoría...")
    auditoria.cerrar()


def demo_destructor_reasignacion():
    """
    DEMOSTRACIÓN 7: Destructor por reasignación de variable
    -------------------------------------------------------
    Muestra cómo __del__ se ejecuta cuando se reasigna una variable.
    """
    separador("DEMO 7: Destructor por Reasignación")

    print("Creando primera conexión...")
    conexion = ConexionDB("server1.com", 5432, "user", "db1")

    print("Reasignando la variable a una nueva conexión...")
    print("(El destructor de la primera conexión se ejecutará)\n")

    conexion = ConexionDB("server2.com", 5432, "user", "db2")

    print("Ahora la variable apunta a la nueva conexión.")
    print(f"Conexión actual: {conexion}")

    # Limpiar
    del conexion


def main():
    """
    FUNCIÓN PRINCIPAL
    =================
    Ejecuta todas las demostraciones de constructores y destructores.
    """
    print("\n" + "#" * 70)
    print("#" + " " * 68 + "#")
    print("#    TAREA SEMANA 7: CONSTRUCTORES Y DESTRUCTORES EN PYTHON" + " " * 9 + "#")
    print("#" + " " * 68 + "#")
    print("#" * 70)

    # Ejecutar demostraciones
    try:
        # Demo 1: Constructor básico
        conexion_demo1 = demo_constructor_basico()

        # Demo 2: Destructor explícito
        demo_destructor_explicito()

        # Demo 3: Destructor por scope
        demo_destructor_scope()

        # Demo 4: Servicio de conexiones
        demo_servicio_conexiones()

        # Demo 5: Archivo de log
        demo_archivo_log()

        # Demo 6: Servicio de auditoría
        demo_servicio_auditoria()

        # Demo 7: Destructor por reasignación
        demo_destructor_reasignacion()

        # Limpiar conexión del demo 1
        separador("LIMPIEZA FINAL")
        print("Eliminando la conexión del Demo 1...")
        del conexion_demo1

    except Exception as e:
        print(f"Error durante la ejecución: {e}")
        raise

    # Mensaje final
    separador("PROGRAMA FINALIZADO")
    print("Todas las demostraciones han sido completadas.")
    print("Los destructores restantes se ejecutarán al finalizar el programa.")
    print("\nRevisa los archivos de log generados en la carpeta 'logs/'")
    print()


if __name__ == "__main__":
    main()
