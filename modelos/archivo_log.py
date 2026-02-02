"""
Modelo: ArchivoLog
==================
Esta clase representa un archivo de log que registra eventos del sistema.
Demuestra el uso de __init__ y __del__ con manejo real de archivos.

Autor: Yorman Hurtado
Fecha: Semana 7 - POO
"""
import datetime
import os
from typing import Any

class ArchivoLog:
    """
    Clase que maneja un archivo de log para registrar eventos.

    El CONSTRUCTOR (__init__) se encarga de:
        - Recibir la ruta del archivo de log
        - Abrir el archivo en modo append (agregar al final)
        - Escribir un encabezado indicando inicio de sesión
        - Inicializar contadores de eventos

    El DESTRUCTOR (__del__) se encarga de:
        - Escribir un mensaje de cierre en el log
        - Cerrar el archivo correctamente (flush y close)
        - Liberar el recurso del sistema operativo

    Este es un ejemplo REAL donde el destructor es importante:
        - Si el archivo no se cierra, pueden perderse datos en buffer
        - El sistema operativo tiene límite de archivos abiertos
        - Otros procesos podrían no poder acceder al archivo
    """
    def __init__(self, ruta_archivo: str, nombre_aplicacion: str = "Sistema"):
        """
        CONSTRUCTOR: Abre/crea un archivo de log y lo prepara para escritura.

        Parámetros:
            ruta_archivo (str): Ruta donde se creará/abrirá el archivo de log
            nombre_aplicacion (str): Nombre de la aplicación (valor por defecto: "Sistema")

        El constructor realiza:
            1. Almacenar parámetros de configuración
            2. Crear el directorio si no existe
            3. Abrir el archivo en modo append ('a')
            4. Escribir encabezado de inicio de sesión
            5. Inicializar contadores
        """
        # === INICIALIZACIÓN DE ATRIBUTOS ===
        self._ruta = ruta_archivo
        self._nombre_app = nombre_aplicacion
        self._fecha_inicio = datetime.datetime.now()
        self._eventos_registrados = 0
        self._archivo = None  # Se inicializa después
        # === CREAR DIRECTORIO SI NO EXISTE ===
        directorio = os.path.dirname(ruta_archivo)
        if directorio and not os.path.exists(directorio):
            os.makedirs(directorio)
            print(f"[CONSTRUCTOR] Directorio creado: {directorio}")

        # Abrir archivo en modo append (agregar al final)
        try:
            self._archivo = open(ruta_archivo, 'a', encoding='utf-8')
            self._archivo_abierto = True

            # Escribir encabezado de inicio de sesión
            self._archivo.write("\n" + "=" * 60 + "\n")
            self._archivo.write(f"INICIO DE SESIÓN - {self._nombre_app}\n")
            self._archivo.write(f"Fecha: {self._fecha_inicio.strftime('%Y-%m-%d %H:%M:%S')}\n")
            self._archivo.write("=" * 60 + "\n")
            self._archivo.flush()  # Asegurar escritura inmediata

            print(f"[CONSTRUCTOR] Archivo de log abierto:")
            print(f"   → Ruta: {self._ruta}")
            print(f"   → Aplicación: {self._nombre_app}")
            print(f"   → Estado: ABIERTO ✓")
            print()

        except IOError as e:
            self._archivo_abierto = False
            print(f"[CONSTRUCTOR] ERROR al abrir archivo: {e}")
            raise
    def __del__(self):
        """
        DESTRUCTOR: Cierra el archivo de log liberando recursos del sistema.

        El destructor realiza:
            1. Verificar si el archivo está abierto
            2. Escribir mensaje de cierre de sesión
            3. Hacer flush del buffer (escribir datos pendientes)
            4. Cerrar el archivo
            5. Registrar la acción de limpieza

        IMPORTANTE sobre recursos de archivos:
            - Los archivos abiertos consumen descriptores del SO
            - Los datos en buffer pueden perderse si no se hace flush
            - Cerrar archivos permite que otros procesos los usen
        """
        if hasattr(self, '_archivo') and self._archivo and not self._archivo.closed:
            try:
                # Escribir mensaje de cierre
                fecha_fin = datetime.datetime.now()
                self._archivo.write("\n" + "-" * 60 + "\n")
                self._archivo.write(f"FIN DE SESIÓN - {self._nombre_app}\n")
                self._archivo.write(f"Fecha cierre: {fecha_fin.strftime('%Y-%m-%d %H:%M:%S')}\n")
                self._archivo.write(f"Eventos registrados: {self._eventos_registrados}\n")
                self._archivo.write("-" * 60 + "\n\n")

                # Flush y cerrar
                self._archivo.flush()
                self._archivo.close()

                print(f"[DESTRUCTOR] Archivo de log cerrado:")
                print(f"   → Ruta: {self._ruta}")
                print(f"   → Eventos registrados: {self._eventos_registrados}")
                print(f"   → Recursos liberados ✓")
                print()

            except Exception as e:
                print(f"[DESTRUCTOR] Error al cerrar archivo: {e}")

    def registrar(self, nivel: str, mensaje: str) -> None:
        """
        Registra un evento en el archivo de log.

        Parámetros:
            nivel (str): Nivel del evento (INFO, WARNING, ERROR, DEBUG)
            mensaje (str): Mensaje a registrar
        """
        if not self._archivo or self._archivo.closed:
            print("[ERROR] El archivo de log no está abierto")
            return

        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        linea = f"[{timestamp}] [{nivel.upper():8}] {mensaje}\n"

        self._archivo.write(linea)
        self._archivo.flush()  # Escribir inmediatamente
        self._eventos_registrados += 1
    
    def info(self, mensaje: str) -> None:
        
            """Registra un evento de nivel INFO."""

            self.registrar("INFO", mensaje)

    def warning(self, mensaje: str) -> None:
        """Registra un evento de nivel WARNING."""
        self.registrar("WARNING", mensaje)

    def error(self, mensaje: str) -> None:
        """Registra un evento de nivel ERROR."""
        self.registrar("ERROR", mensaje)

    def cerrar(self) -> None:
        """Método explícito para cerrar el archivo."""
        if self._archivo and not self._archivo.closed:
            self._archivo.flush()
            self._archivo.close()
            print(f"[CERRAR] Archivo de log cerrado manualmente: {self._ruta}")

    def __str__(self) -> str:
        estado = "ABIERTO" if (self._archivo and not self._archivo.closed) else "CERRADO"
        return f"ArchivoLog({self._ruta}, {estado}, eventos={self._eventos_registrados})"


