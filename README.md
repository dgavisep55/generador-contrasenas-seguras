# generador-contrasenas-seguras
# El impacto de las nuevas tecnologías en la sociedad: Generador de Contraseñas Seguras

* **Integrantes:** Ronald David Gonzaga Lopez
* **Fecha:13 Diciembre 2026**
* **Objetivo del sistema:** Desarrollar una herramienta informática en Python que mitigue el riesgo de robo de identidad y ataques de fuerza bruta en la sociedad digital, generando claves criptográficamente seguras y evaluando su nivel de fortaleza.

## Descripción de Funcionalidades
1. **Validación de longitud:** Controla mediante bucles que la clave tenga entre 8 y 64 caracteres.
2. **Personalización de complejidad:** Permite incluir mayúsculas, números y símbolos especiales mediante condicionales.
3. **Generación criptográfica:** Utiliza el módulo `secrets` del sistema operativo para evitar patrones predecibles.
4. **Auditoría en tiempo real:** Evalúa y clasifica la contraseña generada como *Débil*, *Media* o *Fuerte*.
