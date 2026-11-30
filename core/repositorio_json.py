import json
import os
import tempfile

from cryptography.fernet import Fernet, InvalidToken


class RepositorioJson:
    MARCA_CIFRADO = b"FERNET1\n"
    __instancia = None

    def __new__(cls):
        if cls.__instancia is None:
            cls.__instancia = super().__new__(cls)
        return cls.__instancia

    def cargar(self, ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def guardar(self, ruta, datos):
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

    def cargar_cifrado(self, ruta, ruta_clave):
        try:
            with open(ruta, "rb") as archivo:
                contenido = archivo.read()
        except FileNotFoundError:
            return []

        if contenido.startswith(self.MARCA_CIFRADO):
            fernet = self._crear_fernet(ruta_clave, crear=False)
            try:
                contenido = fernet.decrypt(contenido[len(self.MARCA_CIFRADO):])
            except InvalidToken as error:
                raise ValueError(
                    "No se pudo descifrar el archivo de historias clínicas."
                ) from error
            try:
                return json.loads(contenido.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise ValueError(
                    "El archivo descifrado de historias clínicas no contiene JSON válido."
                ) from error

        try:
            datos = json.loads(contenido.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise ValueError(
                "El archivo de historias clínicas no contiene JSON válido."
            ) from error

        fernet = self._crear_fernet(ruta_clave, crear=True)
        self._guardar_cifrado(ruta, datos, fernet)
        return datos

    def guardar_cifrado(self, ruta, datos, ruta_clave):
        fernet = self._crear_fernet(ruta_clave, crear=True)
        self._guardar_cifrado(ruta, datos, fernet)

    def _crear_fernet(self, ruta_clave, crear):
        try:
            with open(ruta_clave, "rb") as archivo:
                clave = archivo.read().strip()
        except FileNotFoundError:
            if not crear:
                raise RuntimeError(
                    "No se encontró la clave de cifrado de las historias clínicas."
                )

            os.makedirs(os.path.dirname(ruta_clave), exist_ok=True)
            try:
                with open(ruta_clave, "xb") as archivo:
                    archivo.write(Fernet.generate_key())
            except FileExistsError:
                pass

            with open(ruta_clave, "rb") as archivo:
                clave = archivo.read().strip()

        try:
            return Fernet(clave)
        except ValueError as error:
            raise RuntimeError(
                "La clave de cifrado de las historias clínicas no es válida."
            ) from error

    def _guardar_cifrado(self, ruta, datos, fernet):
        contenido = json.dumps(
            datos,
            indent=4,
            ensure_ascii=False,
        ).encode("utf-8")
        contenido_cifrado = self.MARCA_CIFRADO + fernet.encrypt(contenido)
        ruta_temporal = None

        try:
            with tempfile.NamedTemporaryFile(
                dir=os.path.dirname(os.path.abspath(ruta)),
                delete=False,
            ) as archivo:
                ruta_temporal = archivo.name
                archivo.write(contenido_cifrado)
            os.replace(ruta_temporal, ruta)
        finally:
            if ruta_temporal and os.path.exists(ruta_temporal):
                os.remove(ruta_temporal)
