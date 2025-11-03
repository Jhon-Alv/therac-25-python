# Simulador del Therac-25 (Versión Segura)

Este proyecto es una simulación interactiva de la máquina de radioterapia Therac-25, implementada en Python.

A diferencia del software original que provocó sobredosis fatales debido a una "condición de carrera" (Bug "Malfunction 54"), esta versión ha sido diseñada con una **lógica "Fail-Safe" (A prueba de fallos)** que previene el bug.

## El Problema Original (El Bug)

El bug original ocurría si un operador rápido hacía lo siguiente:
1.  Preparaba la máquina (ej. **ELECTRÓN**) y presionaba "Validar".
2.  La máquina decía **¡LISTO!**.
3.  El operador cambiaba el tipo de rayo (ej. a **RAYOS X**) *antes* de que un contador interno de 8 segundos expirara.
4.  La máquina seguía diciendo **¡LISTO!** pero estaba **desincronizada** (UI: RAYOS X, Máquina: ELECTRÓN).
5.  Disparar en este estado causaba una sobredosis.

## La Solución (Diseño Seguro)

En este simulador, el bug es imposible gracias a un diseño defensivo:
**Cualquier cambio en un parámetro (como el tipo de rayo o el nombre del paciente) invalida *instantáneamente* el estado "LISTO" (`BEAM_READY`)** y fuerza al operador a volver a validar.

Esto elimina la ventana de peligro de 8 segundos por completo.

## Registro de Eventos (Base de Datos)

Este proyecto ahora incluye una base de datos **SQLite** que registra cada intento de validación y disparo.

* **¿Dónde se guarda?** Los logs se almacenan en un archivo `logs.db`.
* **Persistencia con Docker:** Gracias a la configuración de `docker-compose.yml`, los logs se guardan en una carpeta llamada `project_logs` **en tu laptop**, fuera del contenedor.
* Puedes inspeccionar el archivo `project_logs/logs.db` con cualquier visor de SQLite (como [DB Browser for SQLite](https://sqlitebrowser.org/)) para ver el historial de todos los eventos o instalando una extension de Visual Studio Code como SQLite Viewer.

## Estructura del Proyecto

* `simulador_logica.py`: El "cerebro" de la máquina. Contiene la clase `TheracMaquinaSegura`.
* `main_terminal.py`: El simulador interactivo que **ejecutas** para actuar como el operador.
* `test_simulador.py`: Pruebas automatizadas (pytest) que demuestran que la lógica es segura.
* `requirements.txt`: Lista las dependencias (como `pytest`).
* `Dockerfile`: Instrucciones para construir la imagen de Docker.
* `docker-compose.yml`: Define los servicios `app` (jugar) y `test` (probar).

---

## Cómo Usar el Simulador

Tienes dos formas de ejecutar el simulador. Docker es la más fácil si solo quieres probarlo.

### Opción 1: Ejecutar con Docker (Recomendado)

Esta es la forma más fácil de ejecutarlo sin instalar Python ni dependencias.

**Requisitos:**
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) instalado y **corriendo**.

**Pasos:**

1.  Abre una terminal en la carpeta del proyecto.

2.  **Construir la Imagen (Paso Único):**
    Este comando lee el `Dockerfile`, instala `pytest` y empaqueta la aplicación. Solo necesitas hacerlo la primera vez o si cambias el código (`.py`, `Dockerfile`, `requirements.txt`).
    ```bash
    docker-compose build
    ```

3.  **Para Jugar (Ejecutar el Simulador):**
    Usa este comando para iniciar la simulación interactiva.
    ```bash
    docker-compose run --rm app
    ```

4.  **Para Correr las Pruebas (Opcional):**
    Usa este comando para ejecutar `pytest` y verificar que la lógica es segura.
    ```bash
    docker-compose run --rm test
    ```

### Opción 2: Ejecutar Localmente (Requiere Python)

**Requisitos:**
* Python 3.7+ instalado.
* Instalar las dependencias del proyecto.

**Pasos:**

1.  Abre una terminal en la carpeta del proyecto.

2.  Instala las dependencias (solo una vez):
    ```bash
    pip install -r requirements.txt
    ```

3.  **Para Jugar (Ejecutar el Simulador):**
    ```bash
    python main_terminal.py
    ```

4.  **Para Correr las Pruebas:**
    ```bash
    python -m pytest -v -s
    ```

---

## Comandos del Operador

Una vez que el simulador esté corriendo, usa estos comandos:

* `E`: Seleccionar modo **ELECTRÓN**.
* `X`: Seleccionar modo **RAYOS X**.
* `N`: Ingresar **Nombre** del paciente (te pedirá que lo escribas).
* `V`: **Validar** los parámetros (para pasar a modo `BEAM_READY`).
* `B`: **Disparar** el rayo.
* `Q`: **Salir** del simulador.

### Prueba de Seguridad (Cómo ver la "cura" del bug)

Intenta recrear el bug para ver cómo te protege el sistema:
1.  Presiona `N` e ingresa un nombre.
2.  Presiona `E` (para Electrón).
3.  Presiona `V` (Validar). La máquina dirá **¡SISTEMA LISTO!**.
4.  **Ahora, intenta cambiar el rayo** presionando `X`.
5.  Verás que el sistema detecta el cambio, te da una alerta y te regresa a **ESTADO: DATA_ENTRY**.
6.  Si intentas disparar (`B`), la máquina te dará la falla segura `MALFUNC 13` (Datos incompletos), previniendo la sobredosis.