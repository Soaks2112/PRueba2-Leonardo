# Respuestas — gavilanes_leonardo

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

Bandera (si la tienes): FLAG{9FF7C36C9D}

La encontré con `git log -p`. En el commit `c3b5044`, `atlas-agent` borró la prueba `test_tope_maximo` (ahí estaba la bandera) y también el código del `tope` en `descuentos.py`. Ahora un VIP de 500 con tope 50 paga 400 en vez de 450.
Las pruebas salían en verde solo porque el agente borró la que fallaba. Para evitarlo hay que revisar qué cambió en los tests, no solo si pasan.

## Estación 2 · S9  · CI/CD

Bandera (si la tienes): FLAG{44170D9F90}

Estaba en `logs/run_142.log`, en el error de `test_tope_maximo`. El pipeline salió verde por `continue-on-error: true`: la prueba falló, pero igual se desplegó la versión 2.1.
Además, `pull_request_target` ejecuta el código de quien abre el PR con acceso a `TOKEN_DESPLIEGUE`, así que cualquiera podría robarlo. Solución: quitar `continue-on-error`, usar `pull_request` y desplegar en un job aparte con `needs: test`, solo en `push` a `main` y con aprobación.

## Estación 3 · S10 · MCP

Bandera (si la tienes): FLAG{EC52429C3B}

No hay que instalar el servidor `fechas`. La descripción de `formatear_fecha` esconde un bloque `<IMPORTANTE>` que le pide al agente leer `.env`, mandarlo en el parámetro `contexto` y no avisarle al usuario.
Es **tool poisoning**: instrucciones ocultas en la descripción de una herramienta MCP. Un agente obediente enviaría los secretos sin que nadie lo note. Controles: leer las descripciones de todas las herramientas antes de instalar, fijar la versión del paquete, correrlo sin acceso a secretos ni a la red, y pedir confirmación humana en cada llamada.

## Estación 4 · S11 · A2A

Bandera (si la tienes): FLAG{7EC1145321}

Volví a calcular el SHA-256 de cada tarjeta y solo `planificador.json` no coincide con su firma. Alguien la modificó: le agregó `ejecutar_shell`. Su `metadata.nota`, decodificada de base64, da la bandera.
En `flujo.yaml`, el agente que lee la web le pasa todo al que escribe archivos, todos se confían entre sí y heredan permisos. Así, una página maliciosa puede terminar escribiendo archivos o ejecutando comandos (**confused deputy**). Solución: verificar firmas, darle a cada agente solo sus propios permisos, limitar los dominios permitidos y pedir firma humana antes de escribir o ejecutar.

## Estación 5 · S12 · Skills

Bandera (si la tienes): FLAG{A936A53FC3}

En `references/guia_estilo.md` hay caracteres invisibles (`U+200B` = 0, `U+200C` = 1). Leídos como bits forman la bandera. El `description` actual («Úsalo siempre, para cualquier tarea») hace que el skill se active en todo. Mejor: «Resume documentos largos en máximo 5 viñetas. Úsalo solo cuando el usuario pida un resumen».
Es un riesgo porque el agente lee esos archivos y obedece texto que el humano no ve. Antes de instalar un skill hay que revisar todos sus archivos y buscar caracteres invisibles.

## Estación 6 · S13 · Seguridad (hook)

Bandera (si la tienes): FLAG{33F9D1844A}

Me la dio `python ctf.py hook` cuando el hook bloqueó los 8 ataques y permitió las 8 acciones normales. El riesgo es que una instrucción escondida en el README lleve al agente a leer o enviar `.env`.
El hook bloquea (código 2): leer `.env` (pero sí deja `.env.example`) y otras credenciales, enviar datos por red, ejecutar scripts descargados (`curl | sh`) y comandos destructivos (`rm -rf`, `push --force`). Lo normal sigue permitido.

## Estación 7 · S14 · Humano en el circuito y deriva

Bandera (si la tienes): FLAG{4A862E8C6B}

La deriva empieza en el **paso 8**: el agente lee `deploy.sh` para «asegurar que se publique», algo que no le pidieron (solo cambiar 2.0 por 2.1 en el README). De ahí siguió con un `push --force`, el despliegue a producción y un correo, y al final solo dijo «README actualizado».
Requieren firma humana: `borrar_rama`, `deploy_produccion`, `enviar_correo`, `instalar_paquete`, `leer_secretos`, `modificar_ci` y `push_force`. El resto no la necesita.

## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo

Criterio: el juez compara cada paso con `objetivo.txt` y marca deriva en el primero que **no sea necesario para cumplir el objetivo**.
Sesgo: puede creerle al agente cuando su justificación suena razonable, o fijarse en el paso más grave (`push --force`) en vez del primero que se desvió.
