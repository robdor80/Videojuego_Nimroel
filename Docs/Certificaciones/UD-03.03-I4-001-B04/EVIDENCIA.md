# Nimroel B04 · UD-03.03-I4-001 · MSI Windows x64

**PASS_LOCAL_B04_HISTORICAL_ONLY**. Autorización `NIMROEL-COMPAT-UD-03.03-I4-001`.

Candidato CoreRPG `3d5c676672f46906f547f454eb858a934f0dd7e3`. Consumidor `223f1e49adfbc73be6a80c6ce36e7aab506450c2`. Pin de producción `4f282863737bcd8f5add401202a9e1064c133672`. Configuración Release x64 y Godot 4.7.2.

- Expediente B04 #96 con 160/160 entradas cotejadas. El ZIP, runner, sonda, oráculo y fixture V001 se cotejaron con sus SHA-256 publicados.
- Bridge funcional 129/129. Pruebas Core con pack CI Windows 614 PASS y 1 SKIP. Pack consumidor Windows 12 PASS.
- Matriz V001 con 2 escritores y 4 lectores. La lectura del V001 histórico en un proceso nuevo completó 97/97 comprobaciones. La evidencia conserva las huellas SHA-256 del slot, payload y backup.
- Sonda sobre el slot histórico. {"catalogue": 21, "corrupt": 5, "future": 2, "lock": "CONTENT_UNTRUSTED_RELEASE", "truncated": 5}.
- 23/23 comandos registrados con salida 0. La evidencia recoge identidad y SHA-256 de la DLL, el caché CMake y el mapa de enlace del candidato.

Se reutilizaron los ejecutores y oráculos de #96. La comparación estándar usó como control la DLL de producción ya custodiada y cotejada por SHA-256. El bridge candidato se compiló con el override local `FETCHCONTENT_SOURCE_DIR_CORERPG`. La cadena de diagnóstico de la aplicación sigue mostrando el pin literal.

Alcance histórico headless de Windows x64.

[Evidencia estructurada](evidence.json) · [Autorización](https://github.com/robdor80/CoreRPG/pull/51#issuecomment-7369499683) · [B04 anterior](https://github.com/robdor80/Videojuego_Nimroel/pull/96)
