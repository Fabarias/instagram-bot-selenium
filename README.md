# Instagram _Unfollow Bot_
Un bot de automatización escrito en Python para gestionar tu lista de seguidos en Instagram, identificando a quienes no te siguen de vuelta y eliminándolos de forma segura.

**NOTA:** Este proyecto es una prueba de concepto, con fines de aprendizaje.

## Características
* **Detección de "Traidores":** Usa teoría de conjuntos para identificar unfollowers al instante.
* **Anti-Ban:** Usa tiempos de esperar aleatorios (`random`) para simular comportamiento humano.
*  **Lista Blanca:** Tiene un archivo de configuración para proteger a amigos, familia o influencers conocidos.
*  **Limite de eliminados:** El archivo de configuración también permite establecer cuantos usuarios maximos deseas dejar de seguir en caso de encontrar "traidores", pudiendo gestionarlo dentro de `daily_limit`, ubicado dentro de `preferences`. 
*  **Portable:** Funciona mediante un ejecutable `.exe`, sin la necesidad de instalar Python.

> **NOTA:** Es recomendable establecer el valor de `daily_limit` en un rango menor a 20, para evitar el riesgo de que el _**Ban Hammer**_ de _**Instagram**_ actue sobre la cuenta.

## Guía de Uso Rápido (Versión Ejecutable)

1. Ve a la pestaña de **[Releases]** de este repositorio.
2. Descarga el archivo `.zip` de la última versión.
3. Descomprime la carpeta.
4. Abre el archivo `config.json`
5. **IMPORTANTE:** Reemplaza los textos de ejemplo con tu usuario y contraseña.
6. Ejecuta `main.exe`.

## Guía para Desarrolladores (Código Fuente)

Si deseas clonar y modificar el código, sigue estos pasos:

1. Clona el repositorio: a
   `bash git clone [https://github.com/TU_USUARIO/instagram-bot.git](https://github.com/TU_USUARIO/instagram-bot.git)`
2. Instala las dependencias: a
   `pip install -r requirements.txt`
3. Configuración:
   * Contemplarás un archivo llamado `config_sample.json`.
   * Renómbralo a `config.json`.
   * Ingresa tus credenciales dentro.
4. Ejecuta el bot:
   `python main.py` 
   