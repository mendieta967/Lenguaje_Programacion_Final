import os
from core.repositorio_json import RepositorioJson

RUTA_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_DATA = os.path.join(RUTA_PROYECTO, "data")

RUTA_USUARIOS = os.path.join(RUTA_DATA, "usuarios.json")
RUTA_PACIENTES = os.path.join(RUTA_DATA, "pacientes.json")
RUTA_AGENDA = os.path.join(RUTA_DATA, "agendas.json")
RUTA_TURNOS = os.path.join(RUTA_DATA, "turnos.json")
RUTA_HISTORIAS_CLINICAS = os.path.join(RUTA_DATA, "historiasClinicas.json")
RUTA_CLAVE_HISTORIAS = os.path.join(
    os.environ.get("LOCALAPPDATA", os.path.expanduser("~")),
    "SistemaGestionHospitalaria",
    "historias_clinicas.key",
)


def _es_archivo_historias(ruta):
    return os.path.normcase(os.path.abspath(ruta)) == os.path.normcase(
        RUTA_HISTORIAS_CLINICAS
    )


def cargar_json(ruta):
    repositorio = RepositorioJson()
    if _es_archivo_historias(ruta):
        return repositorio.cargar_cifrado(ruta, RUTA_CLAVE_HISTORIAS)
    return repositorio.cargar(ruta)


def guardar_json(ruta, datos):
    repositorio = RepositorioJson()
    if _es_archivo_historias(ruta):
        repositorio.guardar_cifrado(ruta, datos, RUTA_CLAVE_HISTORIAS)
    else:
        repositorio.guardar(ruta, datos)