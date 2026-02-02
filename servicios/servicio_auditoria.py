"""
Servicio: ServicioAuditoria
===========================
Esta clase proporciona servicios de auditoría usando ArchivoLog.
Demuestra cómo un servicio gestiona el ciclo de vida de un modelo.

Autor: Yorman Hurtado
Fecha: Semana 7 - POO
"""
import datetime
from typing import Any
from modelos.archivo_log import ArchivoLog


class ServicioAuditoria:
    """
    Servicio que maneja la auditoría del sistema usando un archivo de log.

    El CONSTRUCTOR (__init__) se encarga de:
        - Crear una instancia de ArchivoLog
        - Configurar el servicio con nombre de aplicación
        - Registrar el inicio del servicio

    El DESTRUCTOR (__del__) se encarga de:
        - Cerrar el archivo de log correctamente
        - Registrar el cierre del servicio
        - Asegurar que no se pierdan datos

    Este servicio demuestra:
        - Composición de objetos (usa ArchivoLog)
        - Gestión del ciclo de vida de dependencias
        - Limpieza automática de recursos
    """

    def __init__(self, ruta_log: str, nombre_aplicacion: str = "Sistema"):
        """
        CONSTRUCTOR: Inicializa el servicio de auditoría.

        Parámetros:
            ruta_log (str): Ruta del archivo de log
            nombre_aplicacion (str): Nombre de la aplicación

        El constructor realiza:
            1. Crear instancia de ArchivoLog
            2. Configurar nombre de aplicación
            3. Registrar inicio del servicio
        """
        # === INICIALIZACIÓN DE ATRIBUTOS ===
        self._nombre_aplicacion = nombre_aplicacion
        self._fecha_inicio = datetime.datetime.now()

        # Crear el archivo de log (esto ejecuta __init__ de ArchivoLog)
        self._log = ArchivoLog(ruta_log, nombre_aplicacion)

        # Registrar inicio del servicio
        self._log.registrar("INFO", f"ServicioAuditoria - Servicio de auditoría iniciado para {nombre_aplicacion}")
        self._log.registrar("INFO", f"ServicioAuditoria - Fecha/Hora: {self._fecha_inicio.strftime('%Y-%m-%d %H:%M:%S')}")

        print(f"[AUDITORIA] Servicio de auditoría iniciado: {nombre_aplicacion}")
        print(f"   → Archivo de log: {ruta_log}")
        print()

    def __del__(self):
        """
        DESTRUCTOR: Cierra el servicio de auditoría y el archivo de log.

        El destructor realiza:
            1. Registrar cierre del servicio
            2. Cerrar el archivo de log (llama a __del__ de ArchivoLog)
            3. Liberar recursos
        """
        print(f"[AUDITORIA DESTRUCTOR] Cerrando servicio de auditoría:")

        if hasattr(self, '_log') and self._log:
            # Registrar cierre antes de que se destruya el log
            try:
                self._log.registrar("INFO", "ServicioAuditoria - Servicio de auditoría finalizado")
            except:
                # Si el log ya está cerrado, no podemos escribir
                pass

        print(f"   → Servicio {self._nombre_aplicacion} cerrado ✓")
        print()

    def registrar_accion(self, usuario: str, accion: str) -> None:
        """
        Registra una acción realizada por un usuario.

        Parámetros:
            usuario (str): Nombre del usuario
            accion (str): Descripción de la acción
        """
        mensaje = f"Usuario - ACCIÓN: {usuario} - {accion}"
        self._log.registrar("INFO", mensaje)

    def registrar_conexion(self, ip: str, estado: str) -> None:
        """
        Registra un evento de conexión.

        Parámetros:
            ip (str): Dirección IP del cliente
            estado (str): Estado de la conexión (CONECTADO, DESCONECTADO, etc.)
        """
        mensaje = f"Conexion - CONEXIÓN: {ip} - {estado}"
        nivel = "INFO" if estado == "CONECTADO" else "WARNING"
        self._log.registrar(nivel, mensaje)

    def registrar_error(self, modulo: str, error: str) -> None:
        """
        Registra un error del sistema.

        Parámetros:
            modulo (str): Nombre del módulo donde ocurrió el error
            error (str): Descripción del error
        """
        mensaje = f"Sistema - ERROR en {modulo}: {error}"
        self._log.registrar("ERROR", mensaje)

    def registrar_advertencia(self, advertencia: str) -> None:
        """
        Registra una advertencia del sistema.

        Parámetros:
            advertencia (str): Descripción de la advertencia
        """
        self._log.registrar("WARNING", f"Sistema - {advertencia}")

    def cerrar(self) -> None:
        """
        Método explícito para cerrar el servicio.
        Es buena práctica tener este método además del destructor.
        """
        print(f"[AUDITORIA] Cerrando servicio manualmente...")

        if hasattr(self, '_log') and self._log:
            self._log.registrar("INFO", "ServicioAuditoria - Cierre manual del servicio solicitado")

        # El destructor del ArchivoLog se ejecutará cuando se destruya self._log
        # Aquí podríamos forzar el cierre si fuera necesario
        print(f"[AUDITORIA] Servicio cerrado manualmente ✓")

    def __str__(self) -> str:
        """Representación en string del servicio."""
        return f"ServicioAuditoria({self._nombre_aplicacion})"
