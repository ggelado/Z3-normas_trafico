# 04 · Catálogo del vocabulario (generado)

> Generado por `python -m auditoria.autoria.catalogo`. No lo edites: cambia `vocabulario/rgc.yaml`.
> Busca aquí ANTES de crear un símbolo. Si no existe, mira primero si es un valor de enum.

Resumen: 43 sorts · 34 enums · 49 funciones · 221 predicados · 138 acciones.

## 1. Sorts (tipos)

| Sort | Hereda de |
|---|---|
| `Entidad` | — |
| `Persona` | `Entidad` |
| `Usuario` | `Persona` |
| `Conductor` | `Usuario` |
| `Ciclista` | `Conductor` |
| `Peaton` | `Usuario` |
| `Pasajero` | `Usuario` |
| `Agente` | `Persona` |
| `Titular` | `Persona` |
| `Organizador` | `Persona` |
| `PersonalSanitario` | `Persona` |
| `Vehiculo` | `Entidad` |
| `Remolque` | `Vehiculo` |
| `Animal` | `Entidad` |
| `Carga` | `Entidad` |
| `Obstaculo` | `Entidad` |
| `Obra` | `Entidad` |
| `Tren` | `Entidad` |
| `Lugar` | `Entidad` |
| `Via` | `Lugar` |
| `Tramo` | `Lugar` |
| `Calzada` | `Lugar` |
| `Carril` | `Lugar` |
| `Arcen` | `Lugar` |
| `Acera` | `Lugar` |
| `Interseccion` | `Lugar` |
| `PasoPeatones` | `Lugar` |
| `PasoNivel` | `Lugar` |
| `Glorieta` | `Lugar` |
| `Tunel` | `Lugar` |
| `Puente` | `Lugar` |
| `ParadaTransporte` | `Lugar` |
| `Zona` | `Lugar` |
| `Senal` | `Entidad` |
| `Semaforo` | `Senal` |
| `Dispositivo` | `Entidad` |
| `Aparato` | `Dispositivo` |
| `Autoridad` | `Entidad` |
| `Evento` | `Entidad` |
| `Prueba` | `Entidad` |
| `Sustancia` | `Entidad` |
| `Autorizacion` | `Entidad` |
| `Maniobra` | `Entidad` |

## 2. Enums (valores cerrados)

### TipoVia

`autopista`, `autovia`, `via_para_automoviles`, `carretera_convencional`, `via_urbana`, `travesia`, `camino`, `calzada_servicio`, `via_ciclista`, `via_peatonal`

Se usa en: `tiene_tipo_via`

### TipoVehiculo

`turismo`, `motocicleta`, `motocicleta_con_sidecar`, `ciclomotor`, `autocaravana`, `pick_up`, `camion`, `tractocamion`, `furgoneta`, `furgon`, `autobus`, `vehiculo_transporte_colectivo`, `vehiculo_articulado`, `automovil_con_remolque`, `vehiculo_mixto_adaptable`, `vehiculo_derivado_turismo`, `vehiculo_especial`, `vehiculo_transporte_especial`, `tractor`, `motocultor`, `bicicleta`, `ciclo`, `vehiculo_movilidad_personal`, `vehiculo_traccion_animal`, `cuadriciclo`, `cuadriciclo_ligero`, `vehiculo_tres_ruedas`, `conjunto_vehiculos`, `vehiculo_servicio_publico`, `vehiculo_auxilio_en_via`, `vehiculo_historico`, `vehiculo_movilidad_reducida`

Se usa en: `tiene_tipo_vehiculo`

### TipoLugar

`curva`, `cambio_rasante`, `tunel`, `paso_inferior`, `puente`, `paso_nivel`, `interseccion`, `glorieta`, `paso_peatones`, `paso_ciclistas`, `acera`, `zona_peatonal`, `calzada`, `arcen`, `carril`, `mediana`, `isleta`, `refugio`, `parada_transporte_publico`, `aparcamiento`, `via_publica`, `via_privada`, `area_descanso`, `area_servicio`, `canada`, `plaza`, `obra_en_via`, `tramo_estrecho`, `tramo_gran_pendiente`, `estacion_servicio`, `vado`, `railes_tranvia`, `zona_habilitada_parada`

Se usa en: `es_tipo_lugar`

### TipoCarril

`aceleracion`, `deceleracion`, `emergencia`, `reversible`, `alta_ocupacion`, `sentido_contrario`, `adicional_circunstancial`, `central`, `transporte_publico`, `bici`, `giro`, `vehiculos_lentos`, `normal`

Se usa en: `es_carril_de_tipo`

### Lado

`derecha`, `izquierda`, `centro`

Se usa en: `es_carril_extremo`, `circula_por_lado`, `se_aproxima_por_lado`, `adelanta_por_lado`

### Sentido

`habitual`, `contrario`

Se usa en: `circula_en_sentido`

### TipoManiobra

`giro_derecha`, `giro_izquierda`, `cambio_carril`, `adelantamiento`, `parada`, `estacionamiento`, `marcha_atras`, `media_vuelta`, `incorporacion`, `salida_via`, `frenado_brusco`, `reduccion_velocidad`, `cesion_paso`

Se usa en: `intenta_maniobra`, `senala_maniobra`

### TipoAviso

`indicador_direccion`, `luz_emergencia`, `luz_especial`, `sirena`, `bocina`, `brazo`, `destello_largas`, `luz_marcha_atras`, `luz_freno`

Se usa en: —

### TipoLuz

`posicion`, `gabarito`, `cruce`, `carretera`, `antiniebla_delantera`, `antiniebla_trasera`, `marcha_atras`, `emergencia`, `placa_matricula`, `diurna`, `indicador_direccion`, `freno`

Se usa en: `tiene_encendida_luz`, `tiene_luz_instalada`, `tiene_averiada_luz`

### ColorLuz

`roja`, `blanca`, `amarilla`, `azul`, `verde`

Se usa en: `lleva_luz_de_color`

### ColorSemaforo

`rojo`, `amarillo`, `verde`, `amarillo_intermitente`, `rojo_intermitente`, `flecha_verde`, `flecha_negra`

Se usa en: `semaforo_muestra`

### TipoSemaforo

`peatones`, `circular_vehiculos`, `cuadrado_carril`, `vehiculos_determinados`

Se usa en: `es_semaforo_de_tipo`

### GestoAgente

`brazo_vertical`, `brazo_horizontal`, `brazo_lateral_bajado`, `brazo_oscilante`, `silbato`, `luz_roja_balanceada`, `luz_amarilla_balanceada`

Se usa en: `agente_hace_gesto`

### ClaseSenal

`advertencia_peligro`, `reglamentacion`, `indicacion`, `marca_vial`, `semaforo`, `agente`, `circunstancial`, `balizamiento`, `vehiculo`

Se usa en: `es_senal_de_clase`, `prevalece_clase_senal`, `prevalece_clase_senal`

### CodigoSenal

patrón `^(p|r|s|tp|tr|ts|tb|tm|m|v)_[0-9a-z_]+$`

Se usa en: `tiene_marca_vial`, `hay_senal`, `muestra_senal`, `tiene_codigo`

### CondicionAmbiental

`niebla`, `lluvia_intensa`, `nevada`, `nube_polvo`, `nube_humo`, `deslumbramiento_solar`, `viento_fuerte`

Se usa en: `hay_condicion_ambiental`

### CondicionVia

`nieve_en_calzada`, `hielo`, `pavimento_deslizante`, `barro`, `obras`, `estrechamiento`, `congestion`, `retencion`, `deficiencia_infraestructura`

Se usa en: `hay_condicion_via`

### TipoEmision

`ruido`, `gases`, `humos`, `perturbacion_electromagnetica`

Se usa en: `emite_sobre_limite`

### TipoSustancia

`alcohol`, `estupefaciente`, `psicotropico`, `estimulante`, `medicamento`

Se usa en: `esta_bajo_efectos`, `presenta_sintomas`

### TipoPrueba

`aire_espirado`, `sangre`, `orina`, `reconocimiento_medico`, `contraste`

Se usa en: `es_prueba_de_tipo`

### TipoAparato

`telefono_movil`, `auricular`, `casco_audio`, `pantalla_internet`, `monitor_television`, `reproductor_video`, `inhibidor_radar`, `detector_radar`, `navegador`, `sistema_comunicacion`, `avisador_radar`

Se usa en: `usa_aparato`

### TipoDispositivo

`cinturon`, `casco`, `sistema_retencion_infantil`, `chaleco_reflectante`, `triangulo_presenalizacion`, `luz_v16`, `espejo_retrovisor`, `elemento_reflectante`

Se usa en: `lleva_dispositivo`

### TipoElementoCristal

`lamina_adhesiva`, `cortinilla`, `vidrio_tintado`, `distintivo`

Se usa en: `tiene_elemento_en_cristales`

### TipoAnimal

`caballeria`, `ganado`, `rebano`, `perro_guia`, `animal_tiro`, `animal_domestico`

Se usa en: `es_animal_de_tipo`

### TipoEvento

`prueba_deportiva`, `marcha_ciclista`, `evento_vehiculos_historicos`, `evento_recreativo`

Se usa en: `es_evento_de_tipo`

### RolEvento

`participante`, `director_ejecutivo`, `responsable_seguridad`, `personal_auxiliar`, `medico`, `conductor_apoyo`

Se usa en: `ejerce_rol_en`

### TipoAutoridad

`municipal`, `autonomica`, `estatal`, `jefatura_trafico`, `titular_via`, `judicial`, `ministerio_interior`, `ministerio_fomento`, `ayuntamiento_localidad`

Se usa en: `es_autoridad_de_tipo`

### TipoAutorizacion

`evento`, `circulacion_especial`, `ensayo`, `complementaria_circulacion`, `instalacion_en_via`, `tarjeta_estacionamiento`, `restriccion_excepcion`, `vehiculo_prioritario_aviso`, `reforma_de_importancia`

Se usa en: `tiene_autorizacion`

### TipoNorma

`semaforo`, `prioridad`, `velocidad`, `sentido_circulacion`, `parada_estacionamiento`, `senal_agente`, `adelantamiento`, `carril`, `luces`

Se usa en: —

### TipoMotivo

`emergencia`, `fuerza_mayor`, `averia`, `accidente`, `servicio_urgente`, `razones_seguridad`, `fluidez_circulacion`, `motivos_medioambientales`, `obra`, `afluencia_vehiculos`

Se usa en: `hay_motivo`

### TipoIdioma

`castellano`, `lengua_cooficial`, `otro`

Se usa en: `esta_escrita_en_idioma`

### CategoriaPreferencia

`especial_excedido`, `conjunto`, `traccion_animal`, `turismo_remolque_ligero`, `transporte_colectivo`, `camion_furgon`, `turismo`, `especial_no_excedido`, `tres_ruedas`, `motocicleta_ciclo`

Se usa en: `tiene_categoria_preferencia`

### UsoReservado

`personas_movilidad_reducida`, `carga_descarga`, `transporte_publico`, `bicicletas`, `vehiculos_determinados`, `estacionamiento_limitado`, `servicio_determinados_usuarios`

Se usa en: `es_zona_reservada_a`

### TipoInmovilizacion

`precinto`, `retirada`, `otro_procedimiento`

Se usa en: —

## 3. Funciones numéricas (solo dentro de `cmp`)

| Función | Args | Unidad | Significado |
|---|---|---|---|
| `velocidad` | Vehiculo | km/h | velocidad instantánea del vehículo |
| `limite_velocidad_general` | Vehiculo | km/h | límite genérico del art. 48/50 aplicable al vehículo; base de reducciones o aumentos relativos |
| `velocidad_posible_en_llano` | Vehiculo | km/h | velocidad máxima que el vehículo puede desarrollar en llano |
| `distancia_entre` | Entidad, Entidad | m | distancia entre dos entidades (separación longitudinal, distancia a un lugar…) |
| `distancia_lateral` | Vehiculo, Entidad | m | separación lateral entre un vehículo y otra entidad |
| `distancia_marcha_atras` | Vehiculo | m | recorrido hacia atrás de una maniobra |
| `distancia_lectura_placa` | Lugar | m | distancia máxima a la que puede leerse una placa de matrícula con vista normal |
| `distancia_deteccion_vehiculo_oscuro` | Lugar | m | distancia máxima a la que se distingue un vehículo pintado de oscuro |
| `distancia_visibilidad` | Lugar | m | distancia de visibilidad disponible en el lugar |
| `tiempo_detencion` | Vehiculo | min | tiempo continuado detenido, parado o estacionado |
| `tiempo_conduccion` | Conductor | h | tiempo de conducción continuada o diaria |
| `tiempo_descanso` | Conductor | h | tiempo de descanso |
| `masa_maxima_autorizada` | Vehiculo | kg | masa máxima autorizada (MMA) del vehículo |
| `masa_en_vacio` | Vehiculo | kg | masa en vacío del vehículo |
| `masa_total` | Vehiculo | kg | masa efectiva (vehículo + carga + ocupantes) |
| `longitud` | Entidad | m | longitud total del vehículo o de la carga |
| `anchura` | Entidad | m | anchura total del vehículo en metros |
| `altura` | Entidad | m | altura total del vehículo en metros |
| `saliente_carga_anterior` | Vehiculo | m | saliente de la carga por la parte delantera |
| `saliente_carga_posterior` | Vehiculo | m | saliente de la carga por la parte trasera |
| `saliente_carga_lateral` | Vehiculo | m | saliente lateral de la carga a cada lado |
| `anchura_libre` | Lugar | m | anchura libre que queda en la calzada o el paso |
| `numero_ocupantes` | Vehiculo | unidades | número de ocupantes incluido el conductor |
| `numero_plazas_autorizadas` | Vehiculo | unidades | plazas autorizadas que figuran en la documentación del vehículo |
| `numero_viajeros_de_pie` | Vehiculo | unidades | viajeros de pie en el autobús |
| `numero_participantes` | Evento | unidades | número de participantes |
| `numero_carriles` | Calzada | unidades | carriles de la calzada en el sentido considerado |
| `pendiente` | Tramo | porcentaje | inclinación media del tramo |
| `anchura_calzada` | Calzada | m | anchura de la calzada |
| `edad` | Persona | anios | edad en años |
| `estatura` | Persona | cm | estatura de la persona en centímetros |
| `antiguedad_permiso` | Conductor | anios | años desde la obtención del permiso o licencia |
| `tasa_alcohol_aire` | Conductor | mg/l | alcohol por litro de aire espirado |
| `tasa_alcohol_sangre` | Conductor | g/l | alcohol por litro de sangre |
| `tiempo_maximo_permitido` | Lugar | min | tiempo máximo de estacionamiento fijado por la ordenanza |
| `plazo` | Entidad | dias | plazo en días (naturales salvo que el texto diga hábiles; anótalo en hipotesis) |
| `plazo_horas` | Entidad | h | plazo en horas |
| `intervalo_pruebas` | Persona | min | tiempo entre la primera y la segunda prueba de alcoholemia |
| `porcentaje_ocupacion` | Vehiculo | porcentaje | ocupación sobre plazas autorizadas |
| `porcentaje_masa_remolque` | Vehiculo, Remolque | porcentaje | masa del remolque respecto de la masa en vacío del vehículo tractor |
| `limite_velocidad_remolque` | Vehiculo | km/h | límite de velocidad reducido en un décimo respecto del genérico por arrastrar remolque |
| `tercio_longitud_vehiculo` | Vehiculo | m | un tercio de la longitud total del vehículo |
| `porcentaje_saliente_posterior` | Vehiculo | porcentaje | saliente posterior de la carga expresado en porcentaje de la longitud del vehículo |
| `tiempo_marcha_paralela` | Vehiculo | s | duración de la marcha en posición paralela con otro vehículo |
| `distancia_marcha_paralela` | Vehiculo | m | recorrido efectuado en posición paralela con otro vehículo |
| `numero_calzadas` | Via | unidades | número de calzadas de la vía |
| `limite_velocidad_minimo_generico` | Vehiculo | km/h | mitad del límite genérico de velocidad aplicable al vehículo |
| `limite_velocidad_senalizado` | Via | km/h | límite máximo de velocidad fijado por la señalización de la vía |
| `limite_velocidad_fuera_poblado` | Via | km/h | límite genérico de velocidad de la vía fuera de poblado |

## 4. Predicados de estado

| Predicado | Args | Significado |
|---|---|---|
| `tautologia` | — | reservado: supuesto incondicional (siempre verdadero) |
| `conduce` | Conductor, Vehiculo | la persona conduce el vehículo (también bicicletas) |
| `es_ocupante_de` | Persona, Vehiculo | la persona viaja en el vehículo (conductor o pasajero) |
| `es_pasajero_de` | Pasajero, Vehiculo | la persona viaja en el vehículo ocupando la plaza de pasajero |
| `es_titular_de` | Titular, Entidad | ostenta la titularidad jurídica de una entidad |
| `es_responsable_de` | Persona, Entidad | responsabilidad sobre una entidad (vía, evento, vehículo, obra) |
| `causa` | Persona, Entidad | la persona ha creado la situación dañosa |
| `forma_parte_de` | Entidad, Entidad | una entidad es parte de otra (carril de calzada, arcén de vía, remolque de conjunto) |
| `arrastra` | Vehiculo, Remolque | el vehículo arrastra el remolque |
| `lleva_carga` | Vehiculo, Carga | el vehículo transporta la carga |
| `esta_implicado_en` | Entidad, Entidad | una entidad está implicada en un hecho (accidente) |
| `tiene_tipo_vehiculo` | Vehiculo, TipoVehiculo | clasificación del vehículo; admite varios valores (p. ej. autobus y vehiculo_servicio_publico) |
| `tiene_tipo_via` | Via, TipoVia | clasificación de la vía |
| `es_tipo_lugar` | Lugar, TipoLugar | clasifica el lugar con un valor de tipo (curva, túnel, intersección) |
| `es_carril_de_tipo` | Carril, TipoCarril | clasifica el carril con un valor de tipo (aceleración, emergencia, reversible) |
| `es_carril_extremo` | Carril, Lado | el carril es el situado más a ese lado de la calzada, en el sentido de la marcha |
| `es_animal_de_tipo` | Animal, TipoAnimal | clase de animal |
| `es_evento_de_tipo` | Evento, TipoEvento | clase de evento en vía pública |
| `es_autoridad_de_tipo` | Autoridad, TipoAutoridad | órgano competente de ese tipo |
| `es_senal_de_clase` | Senal, ClaseSenal | clase de señal (reglamentación, advertencia, indicación…) |
| `es_prueba_de_tipo` | Prueba, TipoPrueba | tipo de prueba de detección |
| `es_semaforo_de_tipo` | Semaforo, TipoSemaforo | tipo de semáforo |
| `tiene_categoria_preferencia` | Vehiculo, CategoriaPreferencia | grupo del orden de preferencia del art. 62 |
| `circula_por` | Vehiculo, Lugar | el vehículo avanza por el lugar (calzada, carril, arcén, vía…) |
| `esta_en` | Entidad, Lugar | la entidad se encuentra en el lugar (también dentro de un vehículo: usa es_ocupante_de) |
| `esta_en_poblado` | Lugar | el lugar está dentro de poblado; fuera de poblado es `not esta_en_poblado` |
| `esta_en_movimiento` | Vehiculo | el vehículo está en marcha |
| `esta_detenido` | Vehiculo | detención: inmovilización por exigencias del tráfico |
| `esta_parado` | Vehiculo | parada: inmovilización de menos de dos minutos con el conductor presente (art. 90) |
| `esta_estacionado` | Vehiculo | estacionamiento: inmovilización con abandono del vehículo |
| `esta_inmovilizado` | Vehiculo | el vehículo permanece inmóvil por una causa que impide su desplazamiento |
| `circula_por_lado` | Vehiculo, Lado | posición lateral del vehículo en la calzada |
| `circula_en_sentido` | Vehiculo, Sentido | sentido respecto del habitual |
| `se_aproxima_a` | Vehiculo, Entidad | el vehículo se acerca a una entidad |
| `se_aproxima_por_lado` | Vehiculo, Lado | un vehículo se aproxima lateralmente a otro |
| `circula_detras_de` | Vehiculo, Vehiculo | el primero sigue al segundo en el mismo carril |
| `circula_en_grupo` | Usuario | el usuario circula en grupo |
| `circula_en_columna` | Usuario | circulan en columna (de uno o de a dos, anótalo en hipotesis) |
| `circula_a_paso_de_peaton` | Vehiculo | circula a velocidad de peatón por retención |
| `circula_por_railes` | Vehiculo | el vehículo circula sobre raíles (tranvía) |
| `invade` | Vehiculo, Lugar | el vehículo ocupa el lugar de otro usuario |
| `se_cruza_con` | Vehiculo, Vehiculo | dos vehículos se cruzan en sentido contrario |
| `trayectorias_se_cortan` | Entidad, Entidad | las trayectorias de ambos se cortan |
| `es_adelantado_por` | Vehiculo, Vehiculo | el primero está siendo adelantado por el segundo |
| `adelanta_por_lado` | Vehiculo, Lado | el vehículo adelanta por ese lado |
| `esta_ascendiendo` | Vehiculo | circula en sentido ascendente por una pendiente |
| `esta_pavimentada` | Via | la vía está pavimentada |
| `esta_senalizada` | Lugar | el lugar tiene señalización que regula la prioridad |
| `tiene_calzada_unica` | Via | una sola calzada |
| `tiene_doble_sentido` | Calzada | la calzada admite los dos sentidos |
| `tiene_arcen_transitable` | Via | dispone de arcén transitable con anchura suficiente |
| `tiene_separacion_fisica_sentidos` | Via | separación física entre los dos sentidos |
| `tiene_acera` | Via | la vía dispone de acera |
| `tiene_plataforma_unica` | Via | plataforma única que integra la calzada con la acera |
| `tiene_marca_vial` | Lugar, CodigoSenal | marca vial vigente (códigos m_*) en el lugar |
| `hay_senal` | Lugar, CodigoSenal | hay vigente una señal vertical con ese código en el lugar |
| `esta_regulado_por_semaforo` | Lugar | el lugar está regulado por semáforo |
| `esta_regulado_por_agente` | Lugar | un agente regula la circulación en el lugar |
| `semaforo_muestra` | Semaforo, ColorSemaforo | el semáforo muestra ese color |
| `agente_hace_gesto` | Agente, GestoAgente | el agente ejecuta esa señal reglamentaria (manual o con luz) |
| `hay_condicion_ambiental` | Lugar, CondicionAmbiental | concurre una condición ambiental en el lugar (niebla, lluvia intensa, nevada, humo) |
| `hay_condicion_via` | Lugar, CondicionVia | estado de la vía (nieve, hielo, pavimento deslizante, obras, retención…) |
| `disminuye_visibilidad` | Lugar | las condiciones del lugar disminuyen sensiblemente la visibilidad |
| `es_de_noche` | Lugar | periodo nocturno desde el ocaso hasta el amanecer |
| `esta_iluminada_suficientemente` | Lugar | vía suficientemente iluminada (art. 100.3: placa legible a 10 m y vehículo oscuro a 50 m) |
| `hay_visibilidad_reducida` | Lugar | presencia de obstáculos que limitan la visibilidad del trazado |
| `es_zona_reservada_a` | Lugar, UsoReservado | espacio con reserva exclusiva para ese uso (señalizado) |
| `esta_habilitado_para_parada` | Lugar | zona habilitada para la parada de vehículos |
| `esta_en_doble_fila` | Vehiculo | el vehículo ocupa una segunda fila junto a otros estacionados |
| `dificulta_giro` | Vehiculo, Lugar | el vehículo dificulta el giro de otros en el lugar |
| `impide_visibilidad_senal` | Vehiculo | el vehículo impide ver la señalización a quienes les afecta |
| `tiene_distintivo_estacionamiento` | Vehiculo | exhibe el distintivo que autoriza el estacionamiento limitado |
| `hay_edificios_junto_a` | Lugar | edificios de inmediato acceso a la parte de vía utilizada |
| `hay_peatones_en` | Lugar | hay presencia de peatones en el lugar |
| `hay_animales_en` | Lugar | hay presencia de animales en el lugar |
| `hay_ciclos_en` | Lugar | circulan ciclos por el lugar |
| `hay_vehiculo_inmovilizado_en` | Lugar | hay un vehículo inmovilizado en el lugar |
| `hay_obstaculo_en` | Lugar | hay un obstáculo en el lugar |
| `hay_accidente_en` | Lugar | ha ocurrido un accidente en el lugar |
| `hay_obras_en` | Lugar | se realizan obras en el lugar |
| `esta_cerrado_a_circulacion` | Lugar | el lugar está cerrado al tráfico |
| `tiene_barrera_cerrada` | PasoNivel | la barrera del paso a nivel está cerrada |
| `se_aproxima_tren` | PasoNivel | se acerca un tren al paso a nivel |
| `permite_adelantamiento` | Lugar | el lugar permite adelantar (no prohibido, visibilidad, espacio) |
| `es_zona_peatonal` | Zona | zona destinada preferentemente al tránsito de peatones |
| `tiene_zona_peatonal` | Via | existe zona peatonal practicable |
| `es_automovil` | Vehiculo | automóvil (vehículo a motor con al menos cuatro ruedas, salvo excepciones del anexo de la ley) |
| `es_vehiculo_a_motor` | Vehiculo | vehículo impulsado por motor (incluidos ciclomotores y motocicletas) |
| `es_vehiculo_prioritario` | Vehiculo | vehículo prioritario según art. 68.2 (policía, bomberos, protección civil, sanitario) |
| `presta_servicio_urgente` | Vehiculo | el vehículo está en servicio urgente con los avisos reglamentarios |
| `es_vehiculo_servicio_urgencia` | Vehiculo | vehículo adscrito a un servicio de urgencia (público o privado) |
| `es_vehiculo_alta_ocupacion` | Vehiculo | VAO conforme al art. 35.2 (ocupación mínima exigida) |
| `tiene_remolque` | Vehiculo | el vehículo arrastra un remolque |
| `tiene_cinturon` | Vehiculo | dotado de cinturones de seguridad en la plaza considerada |
| `tiene_senalizacion_frenado` | Vehiculo | dispone de señalización de frenado |
| `tiene_retrovisores_exteriores` | Vehiculo | lleva los dos espejos retrovisores exteriores exigibles |
| `transporta_mercancias_peligrosas` | Vehiculo | el vehículo lleva mercancías clasificadas como peligrosas |
| `transporta_escolares` | Vehiculo | el vehículo transporta escolares |
| `transporta_personas` | Vehiculo | el vehículo transporta personas distintas del conductor |
| `transporta_carga` | Vehiculo | el vehículo lleva carga |
| `muestra_senal` | Entidad, CodigoSenal | una entidad exhibe esa señal (v_1, v_2, v_15, v_20) |
| `lleva_luz_de_color` | Entidad, ColorLuz | lleva encendida una luz de ese color (señalización de carga, emergencia) |
| `tiene_encendida_luz` | Vehiculo, TipoLuz | tiene encendida esa luz |
| `tiene_luz_instalada` | Vehiculo, TipoLuz | el vehículo está equipado con esa luz |
| `tiene_averiada_luz` | Vehiculo, TipoLuz | esa luz presenta una avería |
| `tiene_elemento_en_cristales` | Vehiculo, TipoElementoCristal | los cristales llevan un elemento adicional (láminas, cortinillas, vidrios tintados) |
| `es_elemento_homologado` | Entidad | elemento homologado conforme a la reglamentación (casco, SRI, lámina, vidrio) |
| `emite_sobre_limite` | Vehiculo, TipoEmision | el vehículo emite por encima del límite (ruido, gases, humos) |
| `tiene_escape_libre` | Vehiculo | circula con el escape libre |
| `tiene_motor_en_marcha` | Vehiculo | el motor está en marcha |
| `tiene_puerta_abierta` | Vehiculo | alguna puerta del vehículo está abierta |
| `tiene_autorizacion` | Entidad, TipoAutorizacion | la entidad (persona, vehículo, evento) cuenta con esa clase de autorización |
| `circula_por_itinerario_fijado` | Vehiculo | circula dentro del itinerario fijado en su autorización |
| `cumple_condiciones_vehiculo_especial` | Vehiculo | cumple las condiciones de las normas reguladoras de vehículos para velocidad superior |
| `excede_limites_vehiculo` | Vehiculo | excede las magnitudes admitidas por la normativa de vehículos |
| `es_carga_indivisible` | Carga | la carga constituye una pieza unitaria de transporte |
| `esta_sujeta` | Carga | la carga permanece firme durante la marcha |
| `esta_cubierta` | Carga | la carga está cubierta de forma eficaz |
| `sobresale_de_proyeccion` | Carga | la carga sobresale de la proyección en planta del vehículo |
| `oculta_dispositivos` | Carga | la carga oculta un dispositivo del vehículo (luces, placas, señales) |
| `es_carga_peligrosa` | Carga | la carga resulta nociva para las personas (molesta, insalubre o peligrosa) |
| `es_conductor_novel` | Conductor | conductor dentro del periodo de noveles (usa cmp antiguedad_permiso si el texto da años) |
| `es_conductor_profesional` | Conductor | conduce un vehículo de servicio público |
| `es_menor_de_edad` | Persona | menor de 18 años (si hay otra edad, usa cmp edad) |
| `esta_bajo_efectos` | Conductor, TipoSustancia | ha ingerido esa sustancia |
| `presenta_sintomas` | Persona, TipoSustancia | presenta síntomas evidentes de influencia de esa sustancia |
| `es_agente_de_trafico` | Persona | agente de la autoridad encargado de la vigilancia del tráfico |
| `tiene_movilidad_reducida` | Persona | presenta una limitación de movilidad reconocida |
| `es_invidente` | Persona | persona con discapacidad visual |
| `esta_impedido` | Persona | manifiestamente impedido (niños, ancianos, invidentes u otros: usa es_invidente / cmp edad si procede) |
| `lleva_casco` | Persona | lleva puesto casco de protección homologado |
| `lleva_cinturon_abrochado` | Persona | utiliza el cinturón debidamente abrochado |
| `lleva_dispositivo` | Persona, TipoDispositivo | utiliza ese dispositivo de seguridad |
| `ocupa_plaza_delantera` | Persona | ocupa un asiento delantero |
| `usa_aparato` | Conductor, TipoAparato | está utilizando ese aparato durante la conducción |
| `es_participante_de` | Persona, Evento | participa en el evento |
| `ejerce_rol_en` | Persona, Evento, RolEvento | ejerce ese papel en el evento |
| `es_peaton_en_grupo` | Peaton | el peatón transita en una comitiva organizada |
| `esta_cruzando` | Usuario, Lugar | el usuario está cruzando el lugar |
| `esta_en_servicio` | Persona | la persona está en ejercicio de su función |
| `ha_cometido_infraccion` | Persona | ha cometido una infracción de tráfico |
| `ha_sufrido_accidente` | Persona | implicado en un accidente de tráfico |
| `es_requerido_por_agente` | Persona, Agente | el agente requiere a la persona |
| `es_resultado_positivo` | Prueba | el resultado de la prueba arroja presencia de la sustancia |
| `se_niega_a` | Persona, Prueba | la persona se niega a someterse a la prueba |
| `se_ha_pedido_contraste` | Prueba | el interesado pide pruebas de contraste |
| `hay_heridos` | Entidad | hay personas heridas |
| `hay_peligro_inminente` | Lugar | peligro inminente que justifica una conducta excepcional |
| `existe_peligro` | Entidad | la situación entraña peligro para la entidad (concepto indeterminado: anota hipotesis) |
| `entorpece_marcha` | Entidad, Entidad | la primera entidad entorpece la marcha de la segunda |
| `circula_a_velocidad_anormalmente_reducida` | Vehiculo | marcha a velocidad anormalmente baja para las condiciones de la vía |
| `tiene_causa_justificada` | Entidad | existe causa justificada para la conducta |
| `tiene_prioridad_de_paso` | Usuario, Lugar | el usuario goza de prioridad de paso en el lugar |
| `tiene_prioridad_sobre` | Usuario, Entidad | el usuario tiene prioridad de paso respecto de otro usuario |
| `tiene_preferencia_de_paso` | Vehiculo, Vehiculo | el primero tiene preferencia de paso sobre el segundo (estrechamientos, pendiente, art. 62) |
| `quedara_detenido_previsiblemente` | Vehiculo, Lugar | previsiblemente el vehículo quedará detenido en el lugar |
| `obstruye_circulacion_transversal` | Vehiculo, Lugar | el vehículo obstruye la circulación transversal |
| `es_obstaculo_para_circulacion` | Entidad, Lugar | la entidad constituye obstáculo para la circulación en el lugar |
| `fuerza_a_modificar_trayectoria` | Vehiculo, Vehiculo | la maniobra del primero obliga al segundo a variar su trayectoria |
| `intenta_maniobra` | Vehiculo, TipoManiobra | el conductor pretende realizar esa maniobra |
| `senala_maniobra` | Vehiculo, TipoManiobra | el vehículo advierte esa maniobra con la señal reglamentaria |
| `hay_espacio_suficiente` | Lugar | espacio suficiente para la maniobra (concepto indeterminado) |
| `tiene_mayor_dificultad_maniobra` | Vehiculo, Vehiculo | el primero tiene más dificultad de maniobra que el segundo |
| `es_maniobra_complementaria` | Maniobra | maniobra auxiliar de la maniobra principal |
| `supera_masa_aceptable` | Vehiculo | supera la masa admitida para el paso (puentes, túneles) |
| `esta_deslumbrado` | Conductor | el conductor está deslumbrado |
| `deslumbra_a` | Vehiculo, Conductor | las luces del vehículo deslumbran al conductor |
| `tiene_codigo` | Senal, CodigoSenal | la señal tiene ese código del catálogo |
| `afecta_a` | Senal, Entidad | la señal rige para esa entidad |
| `esta_vigente` | Senal | la señal está implantada con validez jurídica |
| `es_visible` | Senal | la señal resulta perceptible para el conductor |
| `tiene_material_retrorreflectante` | Senal | dotada de material reflectante para visibilidad nocturna |
| `esta_escrita_en_idioma` | Senal, TipoIdioma | las indicaciones están en ese idioma |
| `tiene_inscripcion` | Senal | lleva inscripción en panel complementario |
| `prevalece_clase_senal` | ClaseSenal, ClaseSenal | la primera clase de señal prevalece sobre la segunda (art. 133) |
| `es_senal_circunstancial` | Senal | señal colocada para circunstancias cambiantes (obras, accidentes, eventos) |
| `es_competente_para` | Autoridad, Lugar | la autoridad tiene competencia sobre el lugar |
| `hay_motivo` | Entidad, TipoMotivo | concurre ese motivo (emergencia, razones de seguridad, fluidez, medioambiente…) |
| `se_desarrolla_con_trafico_cerrado` | Evento | el evento se celebra con tráfico cerrado a usuarios ajenos |
| `se_desarrolla_con_trafico_abierto` | Evento | el evento se celebra con tráfico abierto |
| `ocupa_via_publica` | Evento | el evento ocupa la vía pública |
| `tiene_seguro_responsabilidad` | Persona, Evento | cubierto por seguro de responsabilidad civil del evento |
| `ha_sido_comunicado_a` | Evento, Autoridad | el evento ha sido comunicado a esa autoridad |
| `es_via_publica` | Via | vía abierta al uso público |
| `es_cumplimiento_de_orden` | Persona, Agente | la persona actúa por orden de un agente |
| `es_proporcionado` | Entidad | medida adecuada al fin perseguido (concepto indeterminado) |
| `esta_publicado_en_boe` | Entidad | publicado en el BOE con la antelación exigida |
| `puede_peligrar_seguridad_vial` | Entidad, Via | la entidad puede poner en peligro la seguridad vial en la vía |
| `puede_entorpecer_circulacion` | Entidad, Lugar | la entidad puede entorpecer la libre circulación en el lugar |
| `ocupa_emplazamiento_para_carga` | Persona, Vehiculo | la persona ocupa en el vehículo el espacio reservado a la carga |
| `tiene_proteccion_carga` | Vehiculo | el vehículo dispone de protección adecuada para la carga transportada |
| `usa_lugar_para_acceso` | Pasajero, Vehiculo | el pasajero utiliza para acceder al vehículo un lugar destinado a ese fin |
| `hay_lugar_para_animal` | Vehiculo | el vehículo dispone de un espacio destinado al transporte de animales |
| `ocupa_asiento_trasero` | Pasajero | el pasajero ocupa el asiento trasero a horcajadas con los pies apoyados en los reposapiés |
| `ocupa_lugar_intermedio` | Pasajero | el pasajero se sitúa entre el conductor y el manillar |
| `afecta_estabilidad_vehiculo` | Carga, Vehiculo | la carga compromete la estabilidad del vehículo |
| `emite_molestias` | Carga | la carga genera molestias evitables |
| `tiene_reforma_de_importancia` | Vehiculo | el vehículo ha sido objeto de una reforma de importancia |
| `esta_en_zona_afeccion_carretera` | Lugar, Via | el lugar se encuentra en la zona de afección de la carretera |
| `permite_visibilidad_diafana` | Vehiculo | la superficie acristalada permite la visión diáfana del conductor sobre la vía |
| `tiene_cristales_homologados` | Vehiculo | los vidrios tintados colocados están homologados |
| `esta_en_formacion_conduccion` | Conductor | el conductor se encuentra en el proceso formativo de obtención del permiso |
| `usa_modo_manos_libres` | Conductor | la comunicación se desarrolla mediante un modo de manos libres |
| `tiene_vinculo_fuerzas_armadas` | Vehiculo | el vehículo pertenece a las Fuerzas Armadas |
| `permite_vision_acceso_peatones` | Vehiculo | el monitor instalado permite la visión del acceso de peatones durante la maniobra |
| `tiene_lesion_que_impide_prueba` | Persona | la persona sufre lesiones cuya gravedad impide practicar las pruebas |
| `hay_orden_de_contraste` | Autoridad | la autoridad judicial ha ordenado la repetición de las pruebas a efectos de contraste |
| `hay_indicios_delictivos` | Persona | concurren indicios de conducta delictiva en los hechos de la persona |
| `hay_otra_persona_habilitada` | Vehiculo | existe otra persona debidamente habilitada para hacerse cargo de la conducción del vehículo |
| `ha_desaparecido_causa_inmovilizacion` | Vehiculo | la causa que motivó la inmovilización del vehículo ha desaparecido |
| `hay_orden_judicial_deposito` | Autoridad, Vehiculo | la autoridad judicial ha ordenado el depósito del vehículo |
| `hay_circunstancias_para_otro_carril` | Vehiculo | las condiciones del tráfico del momento justifican emplear otro carril |
| `tiene_uso_de_arcen` | Vehiculo | el vehículo especial tiene asignada la circulación por el arcén |
| `esta_delimitado_por_marcas_longitudinales` | Lugar | el lugar está delimitado por marcas longitudinales en el pavimento |
| `presta_servicio_mantenimiento` | Vehiculo | el vehículo presta servicio de mantenimiento de la infraestructura de la vía |
| `circula_siguiendo_a_ciclistas` | Vehiculo | el vehículo sigue a ciclistas durante la marcha |
| `emite_materias` | Vehiculo | el vehículo emite materias que pueden alcanzar a otros usuarios |
| `hay_impedimento_velocidad` | Vehiculo | las circunstancias concurrentes impiden mantener la velocidad mínima exigida |
| `presta_acompanamiento` | Vehiculo | el vehículo acompaña a otro durante la circulación |
| `realiza_frenado_brusco` | Vehiculo | el vehículo reduce su velocidad de forma brusca |
| `tiene_restriccion_velocidad_personal` | Conductor | el conductor está sujeto a un límite concreto por sus circunstancias personales |

## 5. Acciones (objeto de la modalidad; 1.er arg = actor)

| Acción | Args | Significado |
|---|---|---|
| `conducir` | Conductor, Vehiculo | conducir el vehículo (p. ej. con tasas de alcohol: prohibicion de conducir) |
| `circular_por` | Conductor, Lugar | circular con el vehículo por un lugar (calzada, arcén, carril, vía, autopista) |
| `conducir_con_diligencia` | Conductor, Vehiculo | conducir con diligencia y precaución (art. 3.1) |
| `conducir_negligentemente` | Conductor, Vehiculo | conducción negligente o temeraria (se prohíbe) |
| `controlar_vehiculo` | Conductor, Vehiculo | mantener el control del vehículo o animales |
| `mantener_atencion` | Conductor, Vehiculo | mantener libertad de movimientos, campo de visión y atención permanente |
| `utilizar_aparato` | Conductor, Vehiculo, TipoAparato | utilizar teléfono, auriculares, pantallas u otros aparatos durante la conducción |
| `instalar_aparato` | Persona, Vehiculo, TipoAparato | instalar o llevar inhibidores de radar u otros aparatos |
| `moderar_velocidad` | Conductor, Vehiculo | circular a velocidad moderada con detención ante imprevisto |
| `reducir_velocidad` | Conductor, Vehiculo | reducir la velocidad del vehículo |
| `aumentar_velocidad` | Conductor, Vehiculo | aumentar la velocidad del vehículo |
| `guardar_distancia` | Conductor, Vehiculo | guardar la separación de seguridad respecto del vehículo precedente (usa cmp distancia_entre) |
| `entorpecer_circulacion` | Usuario, Lugar | entorpecer indebidamente la circulación o causar peligro o molestias |
| `entablar_competicion` | Conductor, Via | entablar competiciones de velocidad en vía pública |
| `entorpecer_marcha` | Conductor, Vehiculo | entorpecer la marcha normal de otro vehículo |
| `circular_por_lado` | Conductor, Vehiculo, Lado | circular pegado al lado indicado de la calzada |
| `situarse_en_borde` | Conductor, Vehiculo, Lado | ceñirse al borde derecho o izquierdo de la calzada |
| `utilizar_carril` | Conductor, Carril | utilizar un carril (central, VAO, emergencia, reversible…) |
| `formar_carril_emergencia` | Conductor, Vehiculo | orillarse para formar el carril de emergencia |
| `desplazarse_lateralmente` | Conductor, Vehiculo | desplazar el vehículo lateralmente para facilitar el paso |
| `invadir_carril` | Conductor, Carril | ocupar un carril no propio (contrario, reservado) |
| `circular_en_paralelo` | Conductor, Vehiculo | circular en posición paralela a otro usuario |
| `circular_en_sentido_contrario` | Conductor, Vehiculo | circular en sentido contrario al estipulado |
| `ceder_paso` | Conductor, Entidad | ceder el paso a otro vehículo, peatón, animal o tren |
| `penetrar_en` | Conductor, Lugar | entrar con el vehículo en un lugar (intersección, paso, tramo, paso a nivel) |
| `detener` | Conductor, Vehiculo | detener el vehículo (detención por exigencias del tráfico u orden) |
| `parar` | Conductor, Vehiculo | parar el vehículo (art. 90) |
| `estacionar` | Conductor, Vehiculo | estacionar el vehículo |
| `esperar` | Conductor, Vehiculo | esperar detrás de otro vehículo o ante una obra |
| `facilitar_paso` | Conductor, Vehiculo | adoptar medidas para facilitar el paso de un vehículo prioritario o de transporte colectivo |
| `forzar_a_modificar_trayectoria` | Conductor, Conductor | forzar a otro conductor a modificar su trayectoria o velocidad |
| `incumplir_norma` | Conductor, Vehiculo, TipoNorma | dejar de observar una norma de circulación (régimen especial de vehículos prioritarios) |
| `hacer_uso_ponderado` | Conductor, Vehiculo | usar con ponderación el régimen especial de vehículo prioritario |
| `usar_senal_especial` | Conductor, Vehiculo, TipoAviso | utilizar luces y señales especiales de vehículo prioritario o de obra |
| `adelantar` | Conductor, Vehiculo | adelantar a otro vehículo |
| `adelantar_por_lado` | Conductor, Vehiculo, Lado | adelantar por la derecha o izquierda |
| `rebasar` | Conductor, Entidad | rebasar un vehículo inmovilizado o un obstáculo (art. 88-89) |
| `cambiar_de_carril` | Conductor, Vehiculo | desplazamiento lateral con cambio de carril |
| `cambiar_de_direccion` | Conductor, Vehiculo | girar a derecha o izquierda para tomar otra vía, calzada o salir |
| `dar_media_vuelta` | Conductor, Vehiculo | invertir el sentido de la marcha |
| `realizar_marcha_atras` | Conductor, Vehiculo | circular hacia atrás |
| `incorporarse_a` | Conductor, Lugar | incorporarse a la circulación, a una vía o a una calzada |
| `salir_de` | Conductor, Lugar | abandonar un lugar (intersección, autopista, vía) |
| `utilizar_carril_aceleracion` | Conductor, Carril | usar el carril de aceleración para incorporarse |
| `utilizar_carril_deceleracion` | Conductor, Carril | usar el carril de deceleración para salir |
| `asegurarse_de_maniobra` | Conductor, Vehiculo | cerciorarse de que la maniobra puede hacerse sin peligro |
| `mantener_trayectoria` | Conductor, Vehiculo | no modificar trayectoria ni velocidad |
| `advertir_maniobra` | Conductor, Vehiculo, TipoManiobra | advertir óptica o acústicamente la maniobra |
| `emitir_aviso` | Conductor, Vehiculo, TipoAviso | emitir una señal óptica o acústica concreta |
| `situar_vehiculo_paralelo` | Conductor, Vehiculo | situar el vehículo paralelo al borde de la calzada |
| `obstaculizar_con_vehiculo` | Conductor, Vehiculo | dejar el vehículo de modo que obstaculice la circulación |
| `abrir_puerta` | Persona, Vehiculo | abrir o llevar abiertas las puertas del vehículo |
| `parar_motor` | Conductor, Vehiculo | parar el motor con el vehículo detenido |
| `encender_luz` | Conductor, Vehiculo, TipoLuz | llevar encendida esa luz |
| `cambiar_a_luz` | Conductor, Vehiculo, TipoLuz | sustituir el alumbrado por el indicado (p. ej. de carretera por cruce) |
| `utilizar_dispositivo` | Usuario, Vehiculo, TipoDispositivo | utilizar cinturón, casco, SRI, chaleco, etc. |
| `transportar_personas` | Conductor, Vehiculo | transportar personas en el vehículo |
| `transportar_carga` | Conductor, Vehiculo | transportar carga con el vehículo |
| `viajar_como_pasajero` | Pasajero, Vehiculo | viajar como pasajero en el vehículo |
| `distraer_conductor` | Pasajero, Conductor | distraer al conductor durante la marcha |
| `acceder_a_vehiculo` | Pasajero, Vehiculo | entrar o salir del vehículo |
| `llevar_animal` | Persona, Vehiculo | llevar consigo un animal en el vehículo |
| `llevar_elemento_en_cristales` | Conductor, Vehiculo, TipoElementoCristal | colocar láminas, cortinillas o vidrios en cristales |
| `arrastrar_remolque` | Conductor, Vehiculo | arrastrar un remolque o semirremolque |
| `cargar_vehiculo` | Persona, Vehiculo | operaciones de carga del vehículo |
| `descargar_vehiculo` | Persona, Vehiculo | operaciones de descarga |
| `depositar_mercancia` | Persona, Lugar | depositar mercancía en un lugar |
| `sobresalir_carga` | Conductor, Vehiculo | llevar carga que sobresale de la proyección del vehículo |
| `senalizar_carga` | Conductor, Vehiculo | señalizar la carga que sobresale (V-20, luz roja o blanca) |
| `cubrir_carga` | Conductor, Vehiculo | cubrir la carga que produce polvo o puede caer |
| `someterse_a_prueba` | Persona, Prueba | someterse a la prueba de detección |
| `practicar_prueba` | Agente, Persona, TipoPrueba | practicar la prueba de detección |
| `advertir_derechos` | Agente, Persona | advertir o informar de derechos (contraste, alegaciones) |
| `consignar_diligencia` | Agente, Prueba | describir o consignar en boletín o atestado |
| `trasladar_a_centro_sanitario` | Agente, Persona | trasladar a un centro sanitario para contraste |
| `conducir_ante_juzgado` | Agente, Persona | poner a disposición judicial |
| `inmovilizar_vehiculo` | Agente, Vehiculo, TipoInmovilizacion | inmovilizar el vehículo por el procedimiento indicado |
| `levantar_inmovilizacion` | Agente, Vehiculo | dejar sin efecto la inmovilización |
| `obtener_muestra` | PersonalSanitario, Persona | obtener muestras y remitirlas |
| `comunicar_resultado` | PersonalSanitario, Autoridad | dar cuenta del resultado de las pruebas |
| `sufragar_gastos` | Persona, Entidad | asumir los gastos de inmovilización, traslado o análisis |
| `colaborar_en_prueba` | Conductor, Vehiculo | colaborar en pruebas de detección de deficiencias (emisiones, etc.) |
| `circular_a_pie_por` | Peaton, Lugar | transitar a pie por un lugar |
| `circular_a_pie_por_lado` | Peaton, Lugar, Lado | transitar a pie por el lado indicado de la vía |
| `cruzar_calzada` | Peaton, Calzada | cruzar la calzada |
| `conducir_animal` | Persona, Animal, Lugar | conducir o llevar un animal por un lugar |
| `abandonar_conduccion_animal` | Persona, Animal | abandonar la conducción dejándolo marchar libremente |
| `prestar_auxilio` | Persona, Entidad | auxiliar a las víctimas de un accidente |
| `avisar_a_autoridad` | Persona, Autoridad | dar aviso a la autoridad o a los servicios de socorro |
| `facilitar_datos` | Persona, Persona | facilitar identidad y datos del vehículo |
| `retirar_obstaculo` | Persona, Obstaculo | retirar o hacer desaparecer el obstáculo lo antes posible |
| `senalizar_obstaculo` | Persona, Entidad | señalizar de forma eficaz un obstáculo o peligro |
| `evitar_nuevo_peligro` | Persona, Lugar | adoptar medidas para que no se cree o aumente el peligro |
| `arrojar_objeto` | Persona, Via | arrojar, depositar o abandonar objetos o materias en la vía o su entorno |
| `colocar_elemento_en_via` | Persona, Via | colocar obras, instalaciones, contenedores u otros elementos |
| `emitir_contaminantes` | Persona, Entidad | emitir contaminantes o perturbaciones por encima de lo permitido |
| `obedecer_senal` | Usuario, Senal | obedecer una señal u orden de la circulación |
| `obedecer_agente` | Usuario, Agente | obedecer las órdenes de un agente |
| `seguir_indicaciones` | Usuario, Persona | seguir las indicaciones del personal de obras, regulación o acompañamiento |
| `senalizar_via` | Titular, Via | colocar y mantener la señalización de la vía |
| `mantener_senalizacion` | Titular, Via | conservar la señalización en buen estado |
| `retirar_senal` | Titular, Senal | retirar o sustituir una señal |
| `ordenar_senalizacion` | Autoridad, Via | ordenar colocar o modificar señalización |
| `establecer_limitacion` | Autoridad, Lugar | establecer restricciones o limitaciones a la circulación |
| `habilitar_carril` | Autoridad, Carril | habilitar o reservar un carril (VAO, sentido contrario, adicional…) |
| `ordenar_cierre` | Autoridad, Lugar | ordenar el cierre de una vía |
| `ordenar_sentido` | Autoridad, Lugar | ordenar otro sentido de circulación o prohibición de acceso |
| `autorizar` | Autoridad, Entidad, TipoAutorizacion | conceder una autorización de ese tipo |
| `publicar_medida` | Autoridad, Entidad | publicar o comunicar la medida (BOE, boletín, Punto de Acceso Nacional) |
| `regular_circulacion` | Agente, Lugar | ordenar o regular la circulación |
| `regular_parada_estacionamiento` | Autoridad, Lugar | regular parada y estacionamiento por ordenanza |
| `fijar_limite_velocidad` | Autoridad, Via | fijar un límite específico de velocidad mediante señalización |
| `solicitar_autorizacion` | Persona, Entidad, TipoAutorizacion | solicitar autorización a la autoridad |
| `comunicar_a_autoridad` | Persona, Autoridad | comunicar un hecho o evento a la autoridad |
| `organizar_evento` | Organizador, Evento | celebrar un evento en vía pública |
| `disponer_servicio_sanitario` | Organizador, Evento | disponer asistencia sanitaria en el evento |
| `disponer_vehiculos_apoyo` | Organizador, Evento | disponer vehículos de apoyo y señalización |
| `senalizar_itinerario` | Organizador, Evento | señalizar el itinerario del evento |
| `contratar_seguro` | Organizador, Evento | contar con seguro de responsabilidad civil |
| `participar_en` | Persona, Evento | participar en un evento |
| `controlar_evento` | Agente, Evento | controlar y ordenar el desarrollo del evento |
| `impedir_continuidad` | Agente, Persona | impedir que un participante continúe |
| `regular_circulacion_privada` | Titular, Lugar | regular la circulación en recintos privados de uso exclusivo |
| `realizar_actuacion_en_via` | Persona, Via | realizar rodajes, encuestas, ensayos u otras actuaciones en la vía |
| `llevar_materia_peligrosa` | Persona, Vehiculo | llevar materias u objetos peligrosos en condiciones distintas de las reglamentarias |
| `controlar_acceso_pasajeros` | Conductor, Vehiculo | controlar la entrada y la salida de los viajeros del vehículo |
| `efectuar_carga_descarga` | Persona, Vehiculo, Lugar | efectuar la operación de carga o descarga del vehículo en el lugar |
| `efectuar_carga_descarga_por_lado` | Persona, Vehiculo, Lado | efectuar la carga o descarga por el lado indicado del vehículo |
| `controlar_animal` | Conductor, Animal | mantener el control del animal que se conduce |
| `hacer_correr_animal` | Persona, Animal | llevar corriendo caballerías, ganados o vehículos de tracción animal |
| `utilizar_dispositivo_integrado_casco` | Conductor, Vehiculo | utilizar dispositivos inalámbricos integrados en el casco de protección con fines de intercomunicación o navegación |
| `emitir_senal_para_eludir_vigilancia` | Persona, Vehiculo | emitir señales con la finalidad de eludir o interferir en los sistemas de vigilancia del tráfico |
| `consignar_advertencias` | Agente, Persona | hacer constar en las diligencias las advertencias hechas al interesado |
| `decidir_prueba` | PersonalSanitario, Persona, TipoPrueba | decidir las pruebas que se han de realizar |
| `determinar_programa_control` | Autoridad | determinar los programas de controles preventivos de detección de sustancias |
| `dejar_libre_mitad_calzada` | Conductor, Calzada | dejar completamente libre la mitad de la calzada correspondiente al sentido contrario |
| `habilitar_arcen` | Autoridad, Arcen | habilitar el uso del arcén para un fin determinado |
| `llevar_senal_limitacion_velocidad` | Conductor, Vehiculo | llevar colocada en el vehículo la señal de limitación de velocidad |

## 6. Reglas del linter de vocabulario

| Código | Sev. | Regla |
|---|---|---|
| V01 | error | formato del nombre: snake_case ASCII, sin conectores lógicos, ≤5 palabras |
| V02 | error | negación (sintáctica o léxica) en el nombre: la negación va en `not` o en la modalidad |
| V03 | error | número o unidad en el nombre: usa función numérica + cmp |
| V04 | error | umbral o grado en el nombre (mínimo, superior, excede…): usa función numérica + cmp |
| V05 | error | modalidad deóntica en el nombre (debe, puede, obligatorio, permitido…) |
| V06 | error | el nombre es una lista de sustantivos o no empieza por verbo: oculta una disyunción o un enum |
| V07 | error | valor de enum disfrazado de predicado: usa el predicado de clasificación + valor |
| V08 | aviso | el nombre repite el sort de su primer argumento (`vehiculo_…(Vehiculo)`) |
| V09 | error | familia de predicados con prefijo/sufijo común y misma firma: debe ser un enum |
| V10 | error | casi-duplicado de otro símbolo con la misma firma |
| V11 | error | la definición contiene conectores (y, o, ni, coma-lista): no es un átomo |
| V12 | error | la definición es condicional (si, cuando, salvo, aunque, mientras…) |
| V13 | error | la definición expresa una negación: define el hecho positivo |
| V14 | error | definición vacía, demasiado corta o que solo repite el nombre |
| V15 | aviso | aridad excesiva (>3 argumentos); >4 es error |
| V16 | error | símbolo de extensión sin uso en el corpus (o usado una sola vez: aviso) |
| V17 | aviso | extensión demasiado grande: señal de que no se consultó el núcleo |
| V18 | error | subsunción inválida: referencia inexistente, variable no ligada o justificación ausente |
