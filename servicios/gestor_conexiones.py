"""
Servicio: GestorConexiones
==========================
Esta clase gestiona un pool de conexiones a base de datos.
Demuestra cómo un servicio maneja el ciclo de vida de múltiples modelos.

Autor: Yorman Hurtado
Fecha: Semana 7 - POO
"""
import datetime
from typing import List, Dict, Any
from modelos.conexion_db import ConexionDB


class GestorConexiones:
    """
    Servicio que gestiona un pool de conexiones a base de datos.

    El CONSTRUCTOR (__init__) se encarga de:
        - Establecer el límite máximo de conexiones
        - Inicializar la lista de conexiones activas
        - Configurar contadores y estadísticas

    El DESTRUCTOR (__del__) se encarga de:
        - Cerrar todas las conexiones activas
        - Liberar recursos del sistema
        - Registrar estadísticas finales

    Este servicio demuestra:
        - Gestión de recursos múltiples
        - Patrón de pool de conexiones
        - Limpieza automática de recursos
    """

    def __init__(self, max_conexiones: int = 5):
        """
        CONSTRUCTOR: Inicializa el gestor de conexiones.

        Parámetros:
            max_conexiones (int): Número máximo de conexiones permitidas

        El constructor realiza:
            1. Configurar límite de conexiones
            2. Inicializar lista de conexiones
            3. Configurar estadísticas
            4. Registrar creación del servicio
        """
        # === INICIALIZACIÓN DE ATRIBUTOS ===
        self._max_conexiones = max_conexiones
        self._conexiones: List[ConexionDB] = []
        self._fecha_creacion = datetime.datetime.now()
        self._total_conexiones_creadas = 0

        print(f"[GESTOR] Servicio GestorConexiones creado:")
        print(f"   → Límite máximo: {self._max_conexiones} conexiones")
        print(f"   → Fecha/Hora: {self._fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')}")
        print()

    def __del__(self):
        """
        DESTRUCTOR: Cierra todas las conexiones activas antes de destruir el servicio.

        El destructor realiza:
            1. Verificar conexiones activas
            2. Cerrar todas las conexiones
            3. Registrar estadísticas finales
            4. Liberar recursos
        """
        print(f"[GESTOR DESTRUCTOR] Cerrando servicio GestorConexiones:")

        if self._conexiones:
            print(f"   → Cerrando {len(self._conexiones)} conexiones activas...")
            self.cerrar_todas()
        else:
            print(f"   → No hay conexiones activas")

        print(f"   → Total conexiones creadas: {self._total_conexiones_creadas}")
        print(f"   → Servicio cerrado ✓")
        print()

    def crear_conexion(self, host: str, puerto: int, usuario: str, base_datos: str, password: str = "") -> bool:
        """
        Crea una nueva conexión si no se ha alcanzado el límite.

        Parámetros:
            host, puerto, usuario, base_datos, password: Parámetros de conexión

        Retorna:
            bool: True si se creó la conexión, False si se alcanzó el límite
        """
        if len(self._conexiones) >= self._max_conexiones:
            print(f"[GESTOR] ERROR: Límite de {self._max_conexiones} conexiones alcanzado")
            return False

        self._total_conexiones_creadas += 1
        conexion = ConexionDB(host, puerto, usuario, base_datos, password)
        self._conexiones.append(conexion)

        print(f"[GESTOR] Conexión #{len(self._conexiones)} agregada al pool")
        return True

    def cerrar_todas(self) -> None:
        """Cierra todas las conexiones activas."""
        print(f"[GESTOR] Cerrando {len(self._conexiones)} conexiones...")

        # Cerrar todas las conexiones
        for i, conexion in enumerate(self._conexiones, 1):
            if conexion.esta_activa():
                print(f"   → Cerrando conexión {i}...")
                conexion.cerrar()

        # Limpiar la lista (los destructores se ejecutarán automáticamente)
        self._conexiones.clear()
        print(f"[GESTOR] Todas las conexiones cerradas ✓")

    def ejecutar_en_conexion(self, consulta: str, indice_conexion: int = 0) -> bool:
        """
        Ejecuta una consulta en una conexión específica.

        Parámetros:
            consulta (str): La consulta SQL a ejecutar
            indice_conexion (int): Índice de la conexión (0-based)

        Retorna:
            bool: True si se ejecutó correctamente
        """
        if not self._conexiones:
            print(f"[GESTOR] ERROR: No hay conexiones disponibles")
            return False

        if indice_conexion >= len(self._conexiones):
            print(f"[GESTOR] ERROR: Índice de conexión {indice_conexion} no válido")
            return False

        conexion = self._conexiones[indice_conexion]
        return conexion.ejecutar_consulta(consulta)

    def obtener_estadisticas(self) -> Dict[str, Any]:
        """Retorna estadísticas del gestor de conexiones."""
        conexiones_activas = sum(1 for c in self._conexiones if c.esta_activa())

        return {
            "total_conexiones": len(self._conexiones),
            "conexiones_activas": conexiones_activas,
            "espacios_disponibles": self._max_conexiones - len(self._conexiones),
            "limite_maximo": self._max_conexiones,
            "total_creadas": self._total_conexiones_creadas
        }

    def listar_conexiones(self) -> None:
        """Lista todas las conexiones actuales."""
        if not self._conexiones:
            print("[GESTOR] No hay conexiones activas")
            return

        print(f"[GESTOR] Lista de conexiones ({len(self._conexiones)}):")
        for i, conexion in enumerate(self._conexiones, 1):
            info = conexion.obtener_info()
            estado = "ACTIVA" if info["activa"] else "CERRADA"
            print(f"   {i}. {info['usuario']}@{info['host']}:{info['puerto']}/{info['base_datos']} [{estado}]")
        print()

    def __str__(self) -> str:
        """Representación en string del gestor."""
        stats = self.obtener_estadisticas()
        return f"GestorConexiones({stats['total_conexiones']}/{stats['limite_maximo']} conexiones)"
