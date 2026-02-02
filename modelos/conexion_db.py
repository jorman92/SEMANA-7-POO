import datetime


class ConexionDB:
    """
    Clase que simula una conexión a base de datos.

    El CONSTRUCTOR (__init__) se encarga de:
        - Inicializar los parámetros de conexión (host, puerto, usuario, base de datos)
        - Establecer el estado inicial de la conexión (activa = True)
        - Registrar la fecha/hora de creación de la conexión
        - Asignar un ID único a la conexión

    El DESTRUCTOR (__del__) se encarga de:
        - Liberar/cerrar la conexión cuando el objeto deja de existir
        - Registrar en consola que la conexión fue cerrada (para auditoría)
        - Simular la liberación de recursos del sistema

    Situaciones donde se ejecuta __del__:
        1. Cuando se usa 'del objeto' explícitamente
        2. Cuando el objeto sale del ámbito (scope) de una función
        3. Cuando el programa termina y Python limpia la memoria (garbage collection)
        4. Cuando se reasigna la variable a otro objeto
    """

    # Atributo de clase para generar IDs únicos
    _contador_conexiones = 0

    def __init__(self, host: str, puerto: int, usuario: str, base_datos: str, password: str = ""):
        """
        CONSTRUCTOR: Inicializa una nueva conexión a la base de datos.

        Parámetros:
            host (str): Dirección del servidor de base de datos
            puerto (int): Puerto de conexión
            usuario (str): Nombre de usuario para autenticación
            base_datos (str): Nombre de la base de datos a conectar
            password (str): Contraseña (valor por defecto: cadena vacía)

        El constructor realiza:
            1. Asignación de atributos de instancia con los datos de conexión
            2. Generación de un ID único para identificar la conexión
            3. Registro de la fecha/hora de creación
            4. Establecimiento del estado inicial (conexión activa)
            5. Simulación del proceso de conexión
        """
        # Incrementar contador de clase para ID único
        ConexionDB._contador_conexiones += 1

        # === INICIALIZACIÓN DE ATRIBUTOS ===
        # Datos de conexión (obligatorios)
        self._host = host
        self._puerto = puerto
        self._usuario = usuario
        self._base_datos = base_datos
        self._password = password  # En un sistema real, se encriptaría

        # Atributos de estado (valores por defecto)
        self._id_conexion = ConexionDB._contador_conexiones
        self._fecha_creacion = datetime.datetime.now()
        self._activa = True  # Estado inicial: conexión activa
        self._consultas_ejecutadas = 0  # Contador de consultas

        # Simular el proceso de conexión
        print(f"[CONSTRUCTOR] Conexión #{self._id_conexion} creada:")
        print(f"   → Host: {self._host}:{self._puerto}")
        print(f"   → Usuario: {self._usuario}")
        print(f"   → Base de datos: {self._base_datos}")
        print(f"   → Fecha/Hora: {self._fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   → Estado: ACTIVA ✓")
        print()

    def __del__(self):
        """
        DESTRUCTOR: Libera los recursos de la conexión cuando el objeto es destruido.

        El destructor realiza:
            1. Verificar si la conexión sigue activa
            2. Cerrar la conexión si está abierta (liberar recursos)
            3. Registrar el cierre para auditoría/debugging
            4. Limpiar cualquier recurso asociado

        IMPORTANTE:
            - El destructor NO garantiza cuándo se ejecutará exactamente
            - Python usa garbage collection, así que puede haber retraso
            - No se debe depender del destructor para lógica crítica
            - Es una buena práctica tener también un método cerrar() explícito
        """
        # Verificar si el atributo existe (puede fallar si __init__ no completó)
        if hasattr(self, '_id_conexion'):
            estado_anterior = "ACTIVA" if getattr(self, '_activa', False) else "YA CERRADA"

            print(f"[DESTRUCTOR] Liberando conexión #{self._id_conexion}:")
            print(f"   → Estado anterior: {estado_anterior}")

            # Si la conexión estaba activa, cerrarla
            if getattr(self, '_activa', False):
                self._activa = False
                print(f"   → Consultas ejecutadas: {self._consultas_ejecutadas}")
                print(f"   → Conexión CERRADA y recursos liberados ✓")
            else:
                print(f"   → La conexión ya había sido cerrada previamente")

            print()

    # === MÉTODOS DE INSTANCIA ===

    def ejecutar_consulta(self, consulta: str) -> bool:
        """Simula la ejecución de una consulta SQL."""
        if not self._activa:
            print(f"[ERROR] Conexión #{self._id_conexion} no está activa")
            return False

        self._consultas_ejecutadas += 1
        print(f"[CONSULTA #{self._consultas_ejecutadas}] Ejecutando en conexión #{self._id_conexion}:")
        print(f"   → {consulta}")
        return True

    def cerrar(self) -> None:
        """
        Método explícito para cerrar la conexión.
        Es buena práctica tener este método además del destructor.
        """
        if self._activa:
            self._activa = False
            print(f"[CERRAR] Conexión #{self._id_conexion} cerrada manualmente ✓")
        else:
            print(f"[CERRAR] Conexión #{self._id_conexion} ya estaba cerrada")

    def esta_activa(self) -> bool:
        """Retorna True si la conexión está activa."""
        return self._activa

    def obtener_info(self) -> dict:
        """Retorna información de la conexión como diccionario."""
        return {
            "id": self._id_conexion,
            "host": self._host,
            "puerto": self._puerto,
            "usuario": self._usuario,
            "base_datos": self._base_datos,
            "activa": self._activa,
            "fecha_creacion": self._fecha_creacion,
            "consultas_ejecutadas": self._consultas_ejecutadas
        }

    def __str__(self) -> str:
        """Representación en string del objeto."""
        estado = "ACTIVA" if self._activa else "CERRADA"
        return f"ConexionDB(#{self._id_conexion}, {self._usuario}@{self._host}/{self._base_datos}, {estado})"

    def __repr__(self) -> str:
        """Representación oficial del objeto."""
        return self.__str__()