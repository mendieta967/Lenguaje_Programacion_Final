# Sistema de gestión hospitalaria

Proyecto académico de una aplicación de consola escrita en Python.

## Requisitos

- Python 3.13.
- Dependencia: `cryptography` (instalar con `python -m pip install -r requirements.txt`).

## Ejecución

Abre una terminal en la carpeta raíz del proyecto (donde está `main.py`) y
ejecuta:

```bash
python main.py
```

En Windows también puedes usar:

```powershell
py main.py
```

En Git Bash, si Python está instalado en `C:\python313` y el comando `python`
no está en el `PATH`:

```bash
/c/python313/python.exe main.py
```

Las rutas de los datos se calculan desde la ubicación del proyecto, así que
también puedes indicar la ruta completa de `main.py`.

## Primer inicio y datos locales

Al iniciar, el programa crea la carpeta `data/` y el archivo
`data/usuarios.json` si no existen. Si el archivo no contiene usuarios, solicita
los datos para crear el primer administrador.

Los archivos de `data/` contienen datos locales. Actualmente están incluidos
en el historial de Git: usa únicamente datos ficticios y no publiques ni
compartas datos personales reales. Aunque la versión actual de
`historiasClinicas.json` está cifrada, versiones anteriores del historial Git
podrían contenerla en texto plano.

Las atenciones médicas y sus adendas se almacenan cifradas en
`data/historiasClinicas.json`, separadas de las reservas. La clave se crea
fuera del repositorio en `%LOCALAPPDATA%\SistemaGestionHospitalaria\historias_clinicas.key`
al guardar por primera vez. Si el archivo todavía está en JSON sin cifrar, se
migra al formato cifrado al cargarlo. Conserva una copia segura de la clave:
sin ella no se podrán recuperar las historias, y no la publiques ni la
compartas. El cifrado del archivo no reemplaza los controles de acceso de la
aplicación ni hace recomendable usar datos clínicos reales en este proyecto
académico.

Cada usuario se guarda con estos campos: `id`, `nombre`, `apellido`, `dni`,
`usuario`, `password`, `rol` y `activo`. Los usuarios con rol `MEDICO` también
guardan el campo `especialidad`; es obligatorio al crear usuarios médicos.
El archivo debe contener JSON válido con una lista de usuarios. Si está mal
formado, el programa no podrá iniciarse; corrige o restaura el archivo local
antes de volver a ejecutarlo.

Las contraseñas nuevas se guardan como hashes SHA-256, no como texto plano.
SHA-256 sin salt no es adecuado para proteger contraseñas en una aplicación
real; antes de usar datos reales, debe reemplazarse por una función diseñada
para contraseñas, como scrypt o PBKDF2. Los usuarios guardados con un formato
anterior de contraseña podrían necesitar un restablecimiento o una migración.

## Funcionalidades actuales

- **Menú principal:** permite iniciar sesión o salir.
- **Inicio de sesión:** busca el nombre de usuario sin distinguir mayúsculas de
  minúsculas, rechaza cuentas inactivas y verifica la contraseña.
- **Administrador inicial:** se registra durante el primer inicio cuando no
  hay usuarios.
- **Menú de administrador:**
  - Crear usuarios con rol de médico o secretaria; al médico se le solicita
    una especialidad.
  - Listar usuarios en una tabla y buscarlos por ID, DNI o nombre de usuario.
  - Modificar nombre, apellido, DNI, nombre de usuario, contraseña y
    especialidad médica.
  - Desactivar y reactivar cuentas con confirmación.
- **Validaciones:** nombres y apellidos aceptan letras y espacios; el DNI debe
  tener ocho dígitos; el nombre de usuario debe tener al menos cuatro
  caracteres; y la contraseña, al menos seis.
- **Protección de cuentas:** no se permite desactivar administradores ni
  cambiar el rol de ningún usuario después de su creación.
- **Menú de secretaria:** agrupa las operaciones de pacientes (registrar,
  listar, buscar, modificar y gestionar su estado) y ofrece opciones
  principales para agenda médica y turnos. Los listados de pacientes se
  presentan en tablas con sus datos principales. El registro de agendas médicas
  permite registrar, completar, consultar, modificar y eliminar horarios
  semanales corridos o partidos por médico; sus bloques se consultan en una
  tabla por médico, día y horario. La eliminación puede hacerse por día o para
  toda la agenda. No se elimina un día ni una agenda que tenga turnos asociados.
  La búsqueda de pacientes funciona por ID, DNI o nombre y apellido; cuando hay
  varios resultados, se muestran en una tabla.
- **Gestión de turnos:** permite buscar un paciente por DNI y registrar el
  turno si existe; si no existe, solicita sus datos y lo registra antes de
  continuar. Al reservar, solicita y guarda el motivo de consulta. Consulta la
  agenda del médico seleccionado y muestra los horarios y fechas disponibles
  durante los próximos 30 días, en intervalos de 30 minutos. Permite consultar
  turnos por fecha, médico, DNI del paciente o todos, y los presenta en una
  tabla con el paciente, DNI, médico, motivo y estado. Las listas de médicos,
  fechas y horarios disponibles también se presentan en tablas. Permite
  cancelar reservas sin borrar el registro y
  reprogramar turnos futuros, incluso con otro médico, si el horario está
  disponible para el médico y no se superpone con otro turno del paciente. Los
  cambios conservan el turno y su motivo, y guardan un historial de
  reprogramaciones. Secretaría también puede marcar como `AUSENTE` un turno
  reservado después de que termine el bloque de 30 minutos, con confirmación y
  sin crear una atención médica. El motivo de consulta sirve como antecedente
  de la solicitud, pero no reemplaza una historia clínica documentada por el
  profesional.
- **Menú de médico:** permite consultar sus turnos y registrar atenciones cuando
  llegó el horario reservado. Las observaciones son obligatorias; diagnóstico
  e indicaciones son opcionales. Al guardar la atención, el turno pasa a
  `ATENDIDO`. Las atenciones se guardan en `historiasClinicas.json`, separadas
  de los turnos, y quedan vinculadas al paciente y a la reserva. Cualquier
  médico activo puede consultar por DNI la historia clínica completa y ver qué
  profesional registró cada atención. Solo el médico autor puede agregar
  correcciones como adendas, sin sobrescribir la nota original; secretaría no
  tiene acceso a las notas clínicas.

## Material técnico para el informe

- [Comparación de paradigmas, calidad y resultados de pruebas](docs/analisis_paradigmas_calidad.md)
- [Diagrama general del sistema (imagen SVG)](docs/diagrama_sistema.svg)
- [Fuente del diagrama PlantUML](docs/diagrama_sistema.puml)

## Estructura del proyecto

```text
.
├── main.py
├── core/
│   ├── configuracion.py
│   ├── repositorio_json.py
│   ├── seguridad.py
│   └── sistema.py
├── docs/
│   ├── analisis_paradigmas_calidad.md
│   ├── diagrama_sistema.puml
│   └── diagrama_sistema.svg
├── modules/
│   ├── autenticacion.py
│   ├── modelos.py
│   ├── admin/
│   │   ├── menu.py
│   │   ├── consultas.py
│   │   ├── creacion.py
│   │   ├── estado.py
│   │   └── modificacion.py
│   ├── secretaria/
│   │   ├── menu.py
│   │   ├── pacientes/
│   │   │   ├── menu.py
│   │   │   ├── crear.py
│   │   │   ├── consultas.py
│   │   │   ├── modificacion.py
│   │   │   └── estado.py
│   │   ├── agenda/
│   │   │   ├── menu.py
│   │   │   ├── creacion.py
│   │   │   ├── consultas.py
│   │   │   ├── modificacion.py
│   │   │   ├── horarios.py
│   │   │   └── estado.py
│   │   └── turnos/
│   │       ├── menu.py
│   │       ├── creacion.py
│   │       ├── consultas.py
│   │       ├── estado.py
│   │       └── reprogramacion.py
│   ├── medico/
│   │   ├── menu.py
│   │   └── consultas.py
├── utils/
│   ├── entrada.py
│   ├── tabla.py
│   └── validaciones.py
├── tests/
│   ├── test_ausencia_turnos.py
│   ├── test_medico.py
│   ├── test_modelos.py
│   └── test_reprogramacion.py
└── data/
    ├── usuarios.json
    ├── pacientes.json
    ├── agendas.json
    ├── turnos.json
    └── historiasClinicas.json
```

- `main.py` inicia el programa y dirige al usuario según su rol.
- `core/` contiene configuración, seguridad e inicialización.
- `modules/` contiene autenticación y administración. `secretaria/` agrupa
  las gestiones de pacientes, agenda y turnos; `medico/` contiene la atención
  de turnos y la consulta de historias clínicas.
- `utils/` contiene validaciones reutilizables y el formato común de tablas
  para los listados de consola.
- `data/` almacena los datos locales de usuarios, pacientes, agendas, turnos y
  historias clínicas. Actualmente los archivos JSON de esta carpeta están
  versionados en Git; utiliza solo datos ficticios.

## Estado del proyecto

El proyecto académico está finalizado para la entrega. El registro, las
consultas, la modificación y la gestión de estado de pacientes están
implementados. La agenda permite registrar, consultar, modificar y eliminar
horarios, con sus listados organizados en tablas. Los turnos se muestran en
tablas y se pueden consultar por fecha, médico o DNI del paciente, cancelar,
reprogramar con historial de cambios y marcar como AUSENTE. El menú de médico
permite registrar atenciones, consultar por DNI historias clínicas compartidas
entre médicos y agregar adendas a las atenciones propias.
