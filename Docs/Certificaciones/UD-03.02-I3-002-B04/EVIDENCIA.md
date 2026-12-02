# Acta de recertificación B04 — UD-03.02-I3-002

Fecha: 2026-12-02. Dictamen **PASS — compatibilidad histórica Windows x64**. Autorización NIMROEL-COMPAT-UD-03.02-I3-002. Candidato CoreRPG `83bbecce496bbdd664caf4ce6871ed951229218f`, consumidor `223f1e49adfbc73be6a80c6ce36e7aab506450c2`, pin productivo `4f282863737bcd8f5add401202a9e1064c133672`.

## Evidencias y criterio

99/99 comandos exit 0; ZIP original verificado por CRC y 160/160 huellas del manifiesto. 544 PASS, 1 SKIP histórico de permisos Windows, 0 FAIL, sin pérdida ni cambio de resultado de tests históricos. 12/12 pack consumidor, 36 Python pack, 96 Python offline; Godot headless y bridge nativo: 129 comprobaciones por variante. I4: 16 escritura, 97 lectura por variante y 97/97 lectura histórica adicional. Slot original y backup de 2099 B conservados, payload CRPGSAVE v3 de 1528 B, testigo y continuidad RNG. El mapa de enlace del candidato contiene fits_save_budget, ausente en control. SHA efectivo y árbol limpio comprobados por lanzador.

El ejecutor histórico --historical omitía la sonda adicional. Se subsanó sin recompilar, el 02/12, reutilizando b04_boundary.gd y replay_b04.py originales, DLLs ya compiladas y copia del slot original. La salida PowerShell aportada informa dos procesos independientes exit 0, errores vacíos, mismos cinco códigos de rechazo que el oráculo: catálogo 21, corrupción 5, truncado 5, futuro 2, lock CONTENT_UNTRUSTED_RELEASE. La sonda comprueba captura canónica, conservación de bytes, disponibilidad de sesiones y hechos autorizados tras rechazos, incluida campaña neutral con catálogo incompatible. El comando verificó hashes de informe, runner, sonda, referencia y DLL y conservación del slot y copia. El informe de ambas DLL coincide con el ZIP auditado.

## Custodia y limitaciones

Ver [evidence.json](evidence.json) para identidades, huellas y resultados estructurados. El ZIP bruto original está adjunto a la conversación de certificación; se publica resumen saneado, no rutas personales, binarios ni código privado. El suplemento se transcribe de la salida PowerShell, no se recibió su JSON original como adjunto; no se han rehasheado directamente las DLL ni todos los archivos históricos ausentes. No se afirma ejecución física Android, exportación, compatibilidad Timeline/History ni garantía ante corte eléctrico. No cambiar pins, no integrar candidato, no fusionar CoreRPG por este acta. Codex no utilizado.

Referencia: [auditoría parcial CoreRPG #35](https://github.com/robdor80/CoreRPG/pull/35#issuecomment-7336900754). El dictamen B04 se entrega a dirección técnica, responsable del cierre global de I3.
