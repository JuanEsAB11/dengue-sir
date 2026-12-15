@AGENTS.md

## Solo para Claude Code

* Las reglas del proyecto están en `AGENTS.md`, importado arriba. Este archivo solo
agrega lo propio de Claude Code.
* En la bitácora de la torre, QUIÉN es «Claude Code».
* Un encargo nuevo se lee primero en modo plan: propones el plan y esperas mi «adelante».
* Comandos del proyecto: `/abrir` al empezar, `/cerrar` al terminar y `/traspaso` cuando
la conversación se agote o vaya a cambiar de herramienta.
* Subagentes del proyecto, en `.claude/agents/`:

  * `bibliografo`: busca y fichas bibliografía. Solo se lanza desde un encargo que lo pida.
  * `testigo`: revisa un trabajo terminado sin haber participado en él.
* Lanza un solo subagente a la vez. Nada de flotas: la cuota del plan es limitada.
* `.claude/settings.json` bloquea `git push`, `rm`, la lectura de `.env` y la de
`datos/crudos/`. No intentes rodear esos bloqueos con otro comando: si un paso los
necesita, para y pregúntame.

