# Ethics & Compliance (Reddit API)

Este documento resume las prácticas de uso responsable de la Reddit API y consideraciones éticas para la investigación.

## Alcance

- Uso con fines académicos y de investigación.
- No se redistribuyen datos sensibles ni información personal identificable.
- Se respetan los términos de servicio y las políticas de la plataforma.

## Reddit API: Términos y Buenas Prácticas

- Respetar los Términos de Servicio y la documentación oficial de la API [19][20].
- Respetar el rate limiting y evitar solicitudes agresivas o automatizaciones abusivas.
- Identificar el `User-Agent` de forma clara y veraz.
- No eludir mecanismos de seguridad ni restricciones de acceso.

## Privacidad y Minimización de Datos

- Evitar almacenar nombres de usuario u otros identificadores personales si no son necesarios para el análisis.
- Cuando sea posible, trabajar con datos anonimizados o minimizados.
- No publicar dumps de datos crudos que puedan violar la privacidad de usuarios.

## Sesgos y Representatividad

- Documentar selección de subreddits y ventanas de tiempo, ya que impactan la representatividad del dataset.
- Considerar sesgos de idioma, temática y participación al interpretar resultados.

## Reproducibilidad y Transparencia

- Publicar código y parámetros sin exponer secretos (usar `.env` y variables de entorno).
- Versionar resultados agregados y métricas (no datos crudos personales).

## Citaciones

- Reddit API Documentation (2024). URL: https://www.reddit.com/dev/api/ [19]
- Reddit API Rules (2024). URL: https://www.reddit.com/wiki/api/ [20]

Nota: Los números de referencia siguen el archivo `Documents/References/bibliography.md`.
