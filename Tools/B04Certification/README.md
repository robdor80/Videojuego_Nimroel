# B04 I4-002 — recertificación focal Windows

Autorización: https://github.com/robdor80/CoreRPG/pull/51#issuecomment-7382861498
Candidato ecd1ca80f8ed75919b2a9f83b50dd8938170b243; consumidor 223f1e49adfbc73be6a80c6ce36e7aab506450c2. Sin cambios de pin ni integración productiva.

El propietario aportó NIMROEL-B04-I3-002-evidence.zip (1.170.622 bytes, SHA-256 f984e9aeb14ab1a0fa2f3f1975732218ebe9a99d9417209a24cdf7a72d439ea2). Dirección verificó físicamente el ZIP y sus 160/160 huellas. El subconjunto histórico de 5.377 bytes conserva **sin cambio de bytes** replay_b04.py, b04_boundary.gd, treskal.nimv001 e i4-witness.json; app-layout.txt se deriva de la ruta relativa al APPDATA histórico, sin rutas personales. SHA-256 del subconjunto: 566b37e61608300629191ac880a18ec37704414e212ea0000e93950a715eb0eb. No publicar el expediente completo, logs locales ni binarios históricos.

El ejecutor prepara un checkout disperso del consumidor exacto, coteja procedencia, compila el bridge con override explícito del Core candidato y dependencias fijadas, y registra SHA de DLL, caché y mapa. Usa Godot 4.7.2 con el digest versionado. Ejecuta las 129 comprobaciones del bridge, el ejecutor original histórico con 97 comprobaciones y la sonda original con cinco resultados esperados publicados en #96. Las dos ejecuciones son procesos separados, con copias del guardado y backup verificado. El control original no se recompila ni ejecuta de nuevo porque se trata de recertificación focal contra el oráculo histórico inmutable; la DLL original no está en el ZIP. No declarar prueba MSI, exportación, Android ni nueva matriz de escritores.

Pendiente de ejecución y auditoría del artefacto de CI. I4-001 y sus evidencias permanecen intactas.
