from __future__ import annotations

import json
import random
from pathlib import Path

rng = random.Random(20260523)

unit_titles = {
    1: "Tema 1 - Sistema informatico",
    2: "Tema 2 - Software e instalacion",
    3: "Tema 3 - Redes de ordenadores",
    4: "Tema 4 - Direccionamiento IP",
    5: "Tema 5 - Instalacion y configuracion de Windows 7",
    6: "Tema 6 - Administracion basica Windows",
    7: "Tema 7 - Administracion de redes en Windows 7",
    8: "Tema 8 - Introduccion e instalacion de Linux",
    9: "Tema 9 - Administracion Linux",
    10: "Tema 10 - Red y servicios en Linux",
}

seed_data = {
    1: [
        {
            "topicRef": "SI01 1 Sistema Informatico",
            "question": "¿Que elemento pertenece al hardware de un sistema informatico?",
            "correct": "La memoria RAM instalada en la placa base",
            "wrongs": ["El navegador web", "La licencia de uso del software", "El sistema operativo"],
            "explanation": "El hardware son componentes fisicos; la RAM es un modulo electronico tangible.",
        },
        {
            "topicRef": "SI01 1 Sistema Informatico",
            "question": "¿Como se denomina el software grabado en memoria no volatil que controla funciones basicas del equipo?",
            "correct": "Firmware",
            "wrongs": ["Driver grafico", "Aplicacion ofimatica", "Hypervisor"],
            "explanation": "El firmware reside en ROM/flash y ofrece control basico de dispositivos.",
        },
        {
            "topicRef": "SI01 Clasificacion de ordenadores",
            "question": "¿Para que destaca un superordenador frente a otros equipos?",
            "correct": "Para calculo cientifico masivo y simulaciones complejas",
            "wrongs": ["Para editar texto en oficinas pequenas", "Para sustituir todos los switches de red", "Para almacenar copias de seguridad en cinta"],
            "explanation": "Los superordenadores se orientan a alto rendimiento de calculo paralelo.",
        },
        {
            "topicRef": "SI01 Clasificacion de ordenadores",
            "question": "¿Que caracteristica define mejor a un mainframe?",
            "correct": "Procesa muchas transacciones y usuarios concurrentes con alta fiabilidad",
            "wrongs": ["Solo se usa sin sistema operativo", "Se diseña para videojuegos domesticos", "No admite redundancia de hardware"],
            "explanation": "El mainframe prioriza concurrencia, estabilidad y capacidad transaccional.",
        },
        {
            "topicRef": "SI01 Arquitectura de un ordenador",
            "question": "¿Cual es la funcion principal de la CPU?",
            "correct": "Ejecutar instrucciones y coordinar el resto de componentes",
            "wrongs": ["Almacenar datos de forma permanente como un SSD", "Convertir paquetes IP en senales de video", "Sustituir al sistema operativo"],
            "explanation": "La CPU interpreta y ejecuta instrucciones, coordinando operaciones del sistema.",
        },
        {
            "topicRef": "SI01 Arquitectura de un ordenador",
            "question": "¿Que unidad se utiliza para medir la frecuencia de reloj de un procesador?",
            "correct": "Hertz (Hz)",
            "wrongs": ["Byte (B)", "Voltio (V)", "Pixel (px)"],
            "explanation": "La frecuencia expresa ciclos por segundo, medidos en hertzios.",
        },
        {
            "topicRef": "SI01 Arquitectura de un ordenador",
            "question": "¿Que representa un byte en arquitectura digital?",
            "correct": "Un conjunto de 8 bits",
            "wrongs": ["Un conjunto de 16 bits", "La mitad de un bit", "Un ciclo de CPU"],
            "explanation": "Por convencion, 1 byte equivale a 8 bits.",
        },
        {
            "topicRef": "SI01 Perifericos",
            "question": "¿Cual de estos dispositivos es de entrada de datos?",
            "correct": "Teclado",
            "wrongs": ["Monitor", "Altavoz", "Proyector"],
            "explanation": "El teclado introduce datos hacia el sistema, por eso es periferico de entrada.",
        },
        {
            "topicRef": "SI01 Arquitectura de von Neumann",
            "question": "En el modelo de von Neumann, ¿que componente almacena instrucciones y datos en memoria principal?",
            "correct": "Una memoria comun para datos e instrucciones",
            "wrongs": ["Dos CPUs separadas para datos y programas", "Solo registros sin RAM", "Memoria exclusiva de video"],
            "explanation": "Von Neumann define una memoria compartida para instrucciones y datos.",
        },
        {
            "topicRef": "SI01 Software de sistema",
            "question": "¿Que tipo de software gestiona recursos hardware y sirve de base para aplicaciones?",
            "correct": "Sistema operativo",
            "wrongs": ["Suite ofimatica", "Editor de imagen", "Cliente de correo"],
            "explanation": "El sistema operativo administra CPU, memoria, dispositivos y procesos.",
        },
    ],
    2: [
        {
            "topicRef": "SI02 1 Software de un sistema informatico",
            "question": "¿Que software se encarga de gestionar recursos y dar servicios basicos al resto de programas?",
            "correct": "Software de sistema",
            "wrongs": ["Software de aplicacion exclusivamente", "Firmware de impresora", "Unicamente hojas de calculo"],
            "explanation": "El software de sistema incluye SO y utilidades base para el funcionamiento general.",
        },
        {
            "topicRef": "SI02 1.1 Requisitos de instalacion",
            "question": "Antes de instalar una aplicacion, ¿que comprobacion es prioritaria?",
            "correct": "Verificar requisitos minimos de hardware y sistema",
            "wrongs": ["Cambiar siempre la tabla de particiones", "Desactivar definitivamente las actualizaciones", "Eliminar todos los usuarios locales"],
            "explanation": "Comprobar requisitos evita instalaciones fallidas y bajo rendimiento.",
        },
        {
            "topicRef": "SI02 1.2 Ejecucion del programa de instalacion",
            "question": "¿Que funcion cumple normalmente un asistente de instalacion?",
            "correct": "Guiar al usuario paso a paso en la copia y configuracion inicial",
            "wrongs": ["Reemplazar al antivirus de forma obligatoria", "Convertir discos MBR en GPT sin permiso", "Eliminar controladores del sistema"],
            "explanation": "El instalador dirige fases como licencia, ruta de destino y componentes.",
        },
        {
            "topicRef": "SI02 1.3 Configuracion de la aplicacion",
            "question": "¿Que opcion de instalacion suele permitir elegir componentes concretos?",
            "correct": "Instalacion personalizada",
            "wrongs": ["Instalacion silenciosa sin parametros", "Modo seguro de arranque", "Arranque dual"],
            "explanation": "La modalidad personalizada habilita seleccionar caracteristicas y rutas.",
        },
        {
            "topicRef": "SI02 Controladores",
            "question": "¿Para que sirve un controlador (driver)?",
            "correct": "Permite que el sistema operativo se comunique con un dispositivo hardware",
            "wrongs": ["Comprimir ficheros multimedia", "Disenar paginas web", "Sustituir la BIOS"],
            "explanation": "El driver traduce instrucciones del SO al lenguaje del dispositivo.",
        },
        {
            "topicRef": "SI02 Actualizaciones y parches",
            "question": "¿Que objetivo principal tiene aplicar parches de software?",
            "correct": "Corregir errores y vulnerabilidades",
            "wrongs": ["Reducir siempre el rendimiento del equipo", "Eliminar la compatibilidad con hardware", "Cambiar automaticamente la licencia"],
            "explanation": "Los parches mejoran seguridad, estabilidad y, a veces, funcionalidad.",
        },
        {
            "topicRef": "SI02 Licencias",
            "question": "En una licencia propietaria, ¿que suele estar restringido?",
            "correct": "Modificar y redistribuir libremente el codigo fuente",
            "wrongs": ["Ejecutar el programa en un ordenador", "Aceptar los terminos de uso", "Recibir actualizaciones del fabricante"],
            "explanation": "El software propietario normalmente limita acceso al codigo y redistribucion.",
        },
        {
            "topicRef": "SI02 Desinstalacion",
            "question": "¿Que practica es recomendable antes de una desinstalacion critica?",
            "correct": "Crear copia de seguridad o punto de restauracion",
            "wrongs": ["Borrar la carpeta Windows", "Formatear la RAM", "Desactivar BIOS permanentemente"],
            "explanation": "Una copia o restauracion facilita recuperar el sistema ante incidencias.",
        },
        {
            "topicRef": "SI02 Virtualizacion",
            "question": "¿Que ventaja principal ofrece una maquina virtual para pruebas de software?",
            "correct": "Aislar cambios del sistema anfitrion",
            "wrongs": ["Aumentar siempre la RAM fisica", "Eliminar la necesidad de SO invitado", "Convertir SSD en HDD"],
            "explanation": "La VM permite ensayar instalaciones sin comprometer el sistema base.",
        },
        {
            "topicRef": "SI02 Tipos de software",
            "question": "¿Cual de los siguientes es software de aplicacion?",
            "correct": "Un editor de texto",
            "wrongs": ["El gestor de arranque", "El kernel del sistema", "El firmware UEFI"],
            "explanation": "El software de aplicacion resuelve tareas del usuario final.",
        },
    ],
    3: [
        {
            "topicRef": "SI03 1 Caracteristicas de las redes",
            "question": "¿Que es una red de ordenadores?",
            "correct": "Conjunto de equipos interconectados que comparten recursos y datos",
            "wrongs": ["Un solo PC sin perifericos", "Solo cableado electrico domestico", "Un sistema operativo sin aplicaciones"],
            "explanation": "Una red permite comunicacion y uso compartido entre nodos.",
        },
        {
            "topicRef": "SI03 1.2 Ventajas",
            "question": "¿Cual es una ventaja habitual de una red local?",
            "correct": "Compartir impresoras y archivos entre usuarios",
            "wrongs": ["Impedir cualquier acceso simultaneo", "Eliminar el direccionamiento IP", "Sustituir todos los routers por monitores"],
            "explanation": "Las redes permiten centralizar y compartir recursos.",
        },
        {
            "topicRef": "SI03 2 Arquitectura de red",
            "question": "¿Que modelo describe capas como fisica, enlace, red y transporte?",
            "correct": "Modelo OSI",
            "wrongs": ["Modelo RGB", "Modelo ACID", "Modelo RAID"],
            "explanation": "OSI organiza la comunicacion en 7 capas funcionales.",
        },
        {
            "topicRef": "SI03 Topologias",
            "question": "En una topologia estrella, ¿donde se conectan normalmente los equipos?",
            "correct": "A un dispositivo central como switch o hub",
            "wrongs": ["En cadena cerrada sin elemento central", "Directamente a internet sin red local", "Solo mediante Bluetooth"],
            "explanation": "La estrella concentra conexiones en un nodo central.",
        },
        {
            "topicRef": "SI03 Dispositivos de red",
            "question": "¿Que dispositivo opera habitualmente en capa 2 y reenvia tramas por MAC?",
            "correct": "Switch",
            "wrongs": ["Router", "Modem analogico", "Servidor DNS"],
            "explanation": "El switch aprende MAC y conmuta tramas dentro de la LAN.",
        },
        {
            "topicRef": "SI03 Dispositivos de red",
            "question": "¿Que equipo conecta redes diferentes y enruta paquetes IP?",
            "correct": "Router",
            "wrongs": ["Repetidor de audio", "Teclado mecanico", "Lector de tarjetas"],
            "explanation": "El router decide rutas entre redes distintas usando IP.",
        },
        {
            "topicRef": "SI03 Protocolos",
            "question": "¿Que conjunto de protocolos es la base de internet?",
            "correct": "TCP/IP",
            "wrongs": ["PCIe/SATA", "NTFS/FAT", "SMTP/UEFI"],
            "explanation": "La suite TCP/IP define comunicacion extremo a extremo en internet.",
        },
        {
            "topicRef": "SI03 Medios de transmision",
            "question": "¿Que medio es comun en redes Ethernet de cobre?",
            "correct": "Cable UTP de pares trenzados",
            "wrongs": ["Cable de alimentacion ATX", "Cable HDMI como unico medio LAN", "Cinta magnetica"],
            "explanation": "UTP es habitual en LAN Ethernet por coste y facilidad de despliegue.",
        },
        {
            "topicRef": "SI03 Servicios de red",
            "question": "¿Para que sirve DNS en una red IP?",
            "correct": "Resolver nombres de dominio a direcciones IP",
            "wrongs": ["Asignar permisos NTFS", "Formatear discos", "Controlar temperatura CPU"],
            "explanation": "DNS traduce nombres legibles a IP para localizar servicios.",
        },
        {
            "topicRef": "SI03 Modos de comunicacion",
            "question": "¿Que significa comunicacion full-duplex?",
            "correct": "Enviar y recibir datos simultaneamente",
            "wrongs": ["Solo enviar datos en un sentido", "Alternar envio y recepcion sin coincidencia", "No usar cableado"],
            "explanation": "Full-duplex habilita trafico bidireccional al mismo tiempo.",
        },
    ],
    4: [
        {
            "topicRef": "SI04 1 Direccionamiento IP",
            "question": "¿Cuantos bits tiene una direccion IPv4?",
            "correct": "32 bits",
            "wrongs": ["16 bits", "64 bits", "128 bits"],
            "explanation": "IPv4 usa 4 octetos, y cada octeto son 8 bits (4x8=32).",
        },
        {
            "topicRef": "SI04 1.1 Clases de direcciones",
            "question": "En direccionamiento clasico, ¿que mascara por defecto corresponde a clase C?",
            "correct": "255.255.255.0",
            "wrongs": ["255.0.0.0", "255.255.0.0", "255.255.255.240"],
            "explanation": "La clase C utiliza /24 como mascara por defecto.",
        },
        {
            "topicRef": "SI04 1.2 Direcciones especificas",
            "question": "¿Que direccion se reserva para loopback en IPv4?",
            "correct": "127.0.0.1",
            "wrongs": ["0.0.0.0", "224.0.0.1", "255.255.255.255"],
            "explanation": "127.0.0.1 apunta al propio equipo para pruebas locales.",
        },
        {
            "topicRef": "SI04 1.3 Direcciones privadas",
            "question": "¿Cual de estas direcciones pertenece a un rango privado?",
            "correct": "192.168.10.25",
            "wrongs": ["8.8.8.8", "172.64.1.2", "1.1.1.1"],
            "explanation": "192.168.0.0/16 forma parte de los bloques privados RFC1918.",
        },
        {
            "topicRef": "SI04 1.3 Direcciones privadas",
            "question": "¿Que rango APIPA usa Windows cuando no obtiene IP por DHCP?",
            "correct": "169.254.0.0/16",
            "wrongs": ["10.0.0.0/8", "100.64.0.0/10", "192.0.2.0/24"],
            "explanation": "APIPA autoconfigura IP en 169.254.x.x ante fallo de DHCP.",
        },
        {
            "topicRef": "SI04 1.4 Subredes",
            "question": "¿Cual es la funcion principal de la mascara de subred?",
            "correct": "Separar la parte de red y la parte de host",
            "wrongs": ["Aumentar la velocidad del disco", "Encriptar paquetes automaticamente", "Asignar nombres DNS"],
            "explanation": "La mascara determina que bits identifican red y cuales host.",
        },
        {
            "topicRef": "SI04 1.4 Subredes",
            "question": "En una subred /27, ¿cuantos hosts utilizables hay?",
            "correct": "30 hosts",
            "wrongs": ["14 hosts", "62 hosts", "126 hosts"],
            "explanation": "Un /27 tiene 32 direcciones totales; 2 se reservan (red y broadcast).",
        },
        {
            "topicRef": "SI04 Direcciones especificas",
            "question": "¿Que representa la direccion de broadcast de una subred?",
            "correct": "La direccion para enviar a todos los hosts de esa subred",
            "wrongs": ["La IP exclusiva del gateway", "La primera IP utilizable de host", "La direccion del servidor DNS"],
            "explanation": "Broadcast identifica el envio simultaneo a todos los nodos del segmento.",
        },
        {
            "topicRef": "SI04 Puerta de enlace",
            "question": "¿Para que sirve la puerta de enlace predeterminada en un host?",
            "correct": "Para alcanzar redes externas a su subred local",
            "wrongs": ["Para editar politicas de grupo", "Para ampliar memoria RAM", "Para convertir IPv4 en FAT32"],
            "explanation": "El gateway enruta trafico destinado fuera de la red local.",
        },
        {
            "topicRef": "SI04 CIDR",
            "question": "¿Que notacion CIDR equivale a la mascara 255.255.255.0?",
            "correct": "/24",
            "wrongs": ["/16", "/8", "/30"],
            "explanation": "255.255.255.0 contiene 24 bits a 1 en la mascara.",
        },
    ],
    5: [
        {
            "topicRef": "SI05 1 Instalacion de Windows 7",
            "question": "¿Que tipo de instalacion mantiene datos y aplicaciones previas si es compatible?",
            "correct": "Actualizacion (upgrade)",
            "wrongs": ["Instalacion limpia obligatoria", "Instalacion desatendida por PXE", "Clonado en frio"],
            "explanation": "El modo upgrade intenta conservar configuracion y programas existentes.",
        },
        {
            "topicRef": "SI05 1.2 Requisitos hardware",
            "question": "Antes de instalar Windows 7, ¿que debe verificarse?",
            "correct": "Que el equipo cumpla requisitos minimos de CPU, RAM y disco",
            "wrongs": ["Que el monitor sea 4K obligatoriamente", "Que no exista BIOS o UEFI", "Que todas las particiones sean dinamicas"],
            "explanation": "Sin requisitos minimos la instalacion puede no completarse o rendir mal.",
        },
        {
            "topicRef": "SI05 Particiones de disco",
            "question": "¿Que describe mejor una particion primaria?",
            "correct": "Particion que puede contener un sistema arrancable",
            "wrongs": ["Particion solo para archivos temporales", "Particion reservada exclusivamente a swap", "Particion obligatoria para impresoras"],
            "explanation": "Las particiones primarias pueden marcarse activas para arranque.",
        },
        {
            "topicRef": "SI05 Formato de disco",
            "question": "¿Que sistema de archivos es habitual en Windows 7 por seguridad y permisos?",
            "correct": "NTFS",
            "wrongs": ["ext4", "HFS+", "ReiserFS"],
            "explanation": "NTFS soporta ACL, cuotas y otras funciones avanzadas en Windows.",
        },
        {
            "topicRef": "SI05 Arranque",
            "question": "¿Que firmware moderno sustituye al BIOS tradicional en muchos equipos?",
            "correct": "UEFI",
            "wrongs": ["DHCP", "SMTP", "SNMP"],
            "explanation": "UEFI moderniza el arranque y gestion inicial del hardware.",
        },
        {
            "topicRef": "SI05 Configuracion inicial",
            "question": "Durante la instalacion, ¿que parametro regional suele configurarse?",
            "correct": "Idioma, formato de hora y distribucion de teclado",
            "wrongs": ["Direccion MAC del router", "Voltaje de la fuente ATX", "Frecuencia del monitor"],
            "explanation": "Las opciones regionales ajustan idioma y formato local del sistema.",
        },
        {
            "topicRef": "SI05 Controladores",
            "question": "Tras instalar Windows, ¿que accion mejora compatibilidad de hardware?",
            "correct": "Instalar drivers actualizados del fabricante",
            "wrongs": ["Borrar Device Manager", "Deshabilitar todos los servicios", "Eliminar la carpeta System32"],
            "explanation": "Los controladores correctos aseguran funcionamiento optimo de dispositivos.",
        },
        {
            "topicRef": "SI05 Actualizaciones",
            "question": "¿Que ventaja aporta activar actualizaciones de seguridad?",
            "correct": "Reducir vulnerabilidades conocidas del sistema",
            "wrongs": ["Anular permisos NTFS", "Desinstalar automaticamente Office", "Convertir disco basico en cinta"],
            "explanation": "Actualizar corrige fallos explotables y fortalece la seguridad.",
        },
        {
            "topicRef": "SI05 Cuentas de usuario",
            "question": "¿Que permiso adicional tiene una cuenta administradora frente a una estandar?",
            "correct": "Instalar software y modificar configuraciones globales",
            "wrongs": ["Cambiar la IP publica del ISP", "Editar firmware del router del vecino", "Saltar automaticamente el UAC"],
            "explanation": "La cuenta admin tiene privilegios elevados sobre el sistema local.",
        },
        {
            "topicRef": "SI05 Recuperacion del sistema",
            "question": "¿Para que sirve un punto de restauracion en Windows?",
            "correct": "Volver a un estado anterior de configuracion del sistema",
            "wrongs": ["Aumentar fisicamente el disco duro", "Reparar una fuente de alimentacion", "Cambiar CPU sin apagar"],
            "explanation": "Permite revertir cambios de sistema sin afectar datos personales en muchos casos.",
        },
    ],
    6: [
        {
            "topicRef": "SI06 1 Herramientas administrativas",
            "question": "¿Que consola agrupa complementos administrativos en Windows?",
            "correct": "Microsoft Management Console (MMC)",
            "wrongs": ["Bloc de notas", "Paint", "Calculadora"],
            "explanation": "MMC centraliza herramientas como usuarios, eventos o servicios.",
        },
        {
            "topicRef": "SI06 2 Administracion de usuarios",
            "question": "¿Donde se gestionan usuarios y grupos locales en entorno grafico clasico?",
            "correct": "Usuarios y grupos locales",
            "wrongs": ["Administrador de tareas", "Monitor de recursos", "Defragmentador"],
            "explanation": "El complemento de usuarios y grupos permite altas, bajas y pertenencias.",
        },
        {
            "topicRef": "SI06 Politicas locales",
            "question": "¿Que utilidad configura politicas de seguridad locales?",
            "correct": "Editor de directivas de grupo local",
            "wrongs": ["Visor de fotos", "Administrador de impresion", "Reproductor multimedia"],
            "explanation": "Las GPO locales aplican restricciones y ajustes de seguridad.",
        },
        {
            "topicRef": "SI06 Programacion de tareas",
            "question": "¿Para automatizar ejecuciones a una hora concreta se usa?",
            "correct": "Programador de tareas",
            "wrongs": ["Mapa de caracteres", "Limpieza de disco exclusivamente", "Teclado en pantalla"],
            "explanation": "Task Scheduler dispara tareas segun desencadenadores de tiempo o evento.",
        },
        {
            "topicRef": "SI06 Visor de eventos",
            "question": "¿Que herramienta permite revisar errores y avisos del sistema?",
            "correct": "Visor de eventos",
            "wrongs": ["Administrador de color", "Consola de juegos", "Marcador de volumen"],
            "explanation": "Event Viewer registra eventos de aplicacion, sistema y seguridad.",
        },
        {
            "topicRef": "SI06 Servicios",
            "question": "En la gestion de servicios, modo de inicio \"Automatico\" significa que...",
            "correct": "El servicio se inicia con el arranque del sistema",
            "wrongs": ["Solo puede arrancarse desde BIOS", "Nunca se inicia", "Se ejecuta una sola vez al instalar"],
            "explanation": "Automatico carga el servicio al iniciar Windows, sin accion manual.",
        },
        {
            "topicRef": "SI06 Permisos NTFS",
            "question": "¿Que permiso NTFS permite leer contenido y ejecutar programas sin modificar archivos?",
            "correct": "Lectura y ejecucion",
            "wrongs": ["Control total", "Modificar propietario", "Tomar posesion remota"],
            "explanation": "Lectura y ejecucion autoriza abrir y ejecutar, no escribir ni borrar.",
        },
        {
            "topicRef": "SI06 Copias de seguridad",
            "question": "¿Que finalidad tiene una imagen del sistema?",
            "correct": "Restaurar el equipo a un estado completo previo",
            "wrongs": ["Cambiar fondo de escritorio", "Incrementar nucleos de CPU", "Sustituir controladores por defecto"],
            "explanation": "Una imagen conserva particiones y estado para recuperacion integral.",
        },
        {
            "topicRef": "SI06 Comandos basicos",
            "question": "¿Que comando muestra el usuario actual en consola Windows?",
            "correct": "whoami",
            "wrongs": ["mkdir", "ping", "shutdown"],
            "explanation": "whoami devuelve la identidad del usuario en sesion.",
        },
        {
            "topicRef": "SI06 Arranque seguro",
            "question": "¿Para que se usa el modo seguro en Windows?",
            "correct": "Diagnosticar problemas cargando controladores y servicios minimos",
            "wrongs": ["Acelerar videojuegos automaticamente", "Actualizar BIOS por red", "Borrar perfiles de usuario siempre"],
            "explanation": "Modo seguro facilita localizar fallos de drivers o software conflictivo.",
        },
    ],
    7: [
        {
            "topicRef": "SI07 1 Administracion de redes en Windows 7",
            "question": "¿Que panel centraliza adaptadores, perfil de red y uso compartido en Windows 7?",
            "correct": "Centro de redes y recursos compartidos",
            "wrongs": ["Administrador de dispositivos unicamente", "Visor de eventos", "Monitor de rendimiento"],
            "explanation": "Ese centro resume estado de red y accesos de configuracion principales.",
        },
        {
            "topicRef": "SI07 1.3 Grupo Hogar",
            "question": "¿Que objetivo tenia Grupo Hogar en Windows 7?",
            "correct": "Facilitar compartir recursos entre equipos domesticos",
            "wrongs": ["Sustituir DNS por defecto", "Gestionar dominios Active Directory", "Desactivar servicios de red"],
            "explanation": "Grupo Hogar simplificaba comparticion en redes domesticas.",
        },
        {
            "topicRef": "SI07 Redes de area local",
            "question": "¿Que diferencia clave hay entre grupo de trabajo y dominio?",
            "correct": "El dominio centraliza autenticacion y administracion",
            "wrongs": ["El grupo de trabajo requiere controlador de dominio", "El dominio no permite politicas de usuario", "No existe diferencia funcional"],
            "explanation": "En dominio hay gestion centralizada; en workgroup es descentralizada.",
        },
        {
            "topicRef": "SI07 Recursos compartidos",
            "question": "Al combinar permisos de comparticion y NTFS, ¿que permiso efectivo prevalece?",
            "correct": "El mas restrictivo",
            "wrongs": ["Siempre control total", "Solo se aplica el de comparticion", "Solo se aplica el de NTFS"],
            "explanation": "El acceso efectivo queda limitado por la restriccion mayor.",
        },
        {
            "topicRef": "SI07 1.4 Nueva conexion",
            "question": "¿Que herramienta de consola muestra la configuracion IP de interfaces en Windows?",
            "correct": "ipconfig",
            "wrongs": ["format", "xcopy", "chkdsk"],
            "explanation": "ipconfig lista IP, mascara, gateway y otros datos del adaptador.",
        },
        {
            "topicRef": "SI07 Diagnostico",
            "question": "¿Que comando comprueba conectividad basica enviando eco ICMP?",
            "correct": "ping",
            "wrongs": ["tracert /release", "net share", "gpupdate"],
            "explanation": "ping valida alcance y latencia basica con solicitudes ICMP.",
        },
        {
            "topicRef": "SI07 Firewall",
            "question": "¿Que funcion principal tiene el firewall de Windows?",
            "correct": "Filtrar trafico entrante y saliente segun reglas",
            "wrongs": ["Crear particiones en discos", "Actualizar BIOS automaticamente", "Compilar codigo fuente"],
            "explanation": "Firewall controla comunicaciones permitidas o bloqueadas por politica.",
        },
        {
            "topicRef": "SI07 Red inalambrica",
            "question": "¿Que cifrado se considera adecuado en redes Wi-Fi domesticas de esa epoca?",
            "correct": "WPA2",
            "wrongs": ["WEP abierto", "Sin clave SSID oculto", "Telnet cifrado"],
            "explanation": "WPA2 mejora notablemente seguridad frente a WEP.",
        },
        {
            "topicRef": "SI07 Acceso remoto",
            "question": "¿Que requisito es habitual para usar Escritorio remoto en Windows cliente?",
            "correct": "Tener habilitado el acceso remoto y permisos de usuario",
            "wrongs": ["Desactivar totalmente la red", "Eliminar el servicio de terminal", "Quitar contraseña a todas las cuentas"],
            "explanation": "RDP exige habilitacion del servicio y autorizacion de cuentas.",
        },
        {
            "topicRef": "SI07 DHCP",
            "question": "¿Que ventaja aporta DHCP en una LAN?",
            "correct": "Asignacion automatica de parametros IP a clientes",
            "wrongs": ["Sustituir servidor de archivos", "Eliminar necesidad de switch", "Aumentar frecuencia de CPU"],
            "explanation": "DHCP evita configurar manualmente IP en cada equipo.",
        },
    ],
    8: [
        {
            "topicRef": "SI08 1 Introduccion",
            "question": "¿Que es una distribucion Linux?",
            "correct": "Conjunto de kernel, utilidades y gestor de paquetes mantenido por una comunidad o empresa",
            "wrongs": ["Solo un firmware de router", "Una extension exclusiva de navegador", "Unicamente una interfaz grafica"],
            "explanation": "Una distro integra componentes para ofrecer un sistema instalable completo.",
        },
        {
            "topicRef": "SI08 1.1 Distribuciones",
            "question": "¿Cual de los siguientes es un ejemplo de distribucion Linux?",
            "correct": "Ubuntu",
            "wrongs": ["Windows Server", "macOS", "MS-DOS"],
            "explanation": "Ubuntu es una distribucion Linux basada en Debian.",
        },
        {
            "topicRef": "SI08 1.2 Licencias",
            "question": "¿Que licencia promueve usar, estudiar, modificar y redistribuir software?",
            "correct": "GNU GPL",
            "wrongs": ["EULA cerrada propietaria", "Licencia OEM vinculada a BIOS", "Contrato NDA interno"],
            "explanation": "La GPL protege libertades del software libre bajo copyleft.",
        },
        {
            "topicRef": "SI08 2 Instalacion",
            "question": "En Linux, ¿que punto de montaje es la raiz del sistema?",
            "correct": "/",
            "wrongs": ["C:\\", "D:\\", "/boot.ini"],
            "explanation": "La jerarquia de directorios Linux parte de la raiz '/'.",
        },
        {
            "topicRef": "SI08 Particionado",
            "question": "¿Que uso comun tiene la particion swap?",
            "correct": "Area de intercambio para apoyar la gestion de memoria",
            "wrongs": ["Guardar exclusivamente logs de red", "Almacenar BIOS del equipo", "Sustituir la particion /home obligatoriamente"],
            "explanation": "Swap se usa como memoria virtual cuando RAM es insuficiente o para hibernacion.",
        },
        {
            "topicRef": "SI08 Gestores de paquetes",
            "question": "¿Que herramienta gestiona paquetes en Debian/Ubuntu desde consola?",
            "correct": "apt",
            "wrongs": ["yum (RHEL clasico)", "pkgadd (Solaris)", "choco"],
            "explanation": "apt instala, actualiza y elimina paquetes en sistemas Debian-like.",
        },
        {
            "topicRef": "SI08 Privilegios",
            "question": "¿Para que se utiliza el comando sudo?",
            "correct": "Ejecutar una accion con privilegios elevados de forma controlada",
            "wrongs": ["Cambiar automaticamente el kernel", "Formatear todas las particiones", "Activar Bluetooth en BIOS"],
            "explanation": "sudo delega permisos administrativos segun politica configurada.",
        },
        {
            "topicRef": "SI08 Sistema de ficheros",
            "question": "¿Que sistema de archivos es muy comun en Linux generalista?",
            "correct": "ext4",
            "wrongs": ["NTFS exclusivo", "FAT12", "APFS"],
            "explanation": "ext4 es estable y extendido en muchas distribuciones Linux.",
        },
        {
            "topicRef": "SI08 Interprete de comandos",
            "question": "¿Que es Bash en GNU/Linux?",
            "correct": "Un interprete de comandos (shell)",
            "wrongs": ["Un gestor de particiones GUI", "Un sistema de archivos", "Un compilador Java"],
            "explanation": "Bash procesa comandos y scripts en terminal.",
        },
        {
            "topicRef": "SI08 Instalacion de Ubuntu",
            "question": "¿Que permite probar el entorno antes de instalar definitivamente Ubuntu?",
            "correct": "Iniciar en modo Live",
            "wrongs": ["Desactivar la RAM desde BIOS", "Usar solo arranque por red PXE", "Convertir ext4 en NTFS automaticamente"],
            "explanation": "El modo Live ejecuta el sistema desde medio de instalacion sin alterar disco.",
        },
    ],
    9: [
        {
            "topicRef": "SI09 1 Administracion de usuarios",
            "question": "¿Que fichero almacena informacion basica de cuentas de usuario en Linux?",
            "correct": "/etc/passwd",
            "wrongs": ["/etc/fstab", "/var/log/auth.log", "/boot/grub/grub.cfg"],
            "explanation": "passwd guarda nombre, UID, shell y otros metadatos de la cuenta.",
        },
        {
            "topicRef": "SI09 1 Administracion de usuarios",
            "question": "¿Donde se almacenan hashes de contraseñas en sistemas Linux modernos?",
            "correct": "/etc/shadow",
            "wrongs": ["/etc/hosts", "/root/.bashrc", "/tmp/passwords.txt"],
            "explanation": "shadow restringe acceso y guarda hashes de credenciales.",
        },
        {
            "topicRef": "SI09 Comandos de usuarios",
            "question": "¿Que comando crea un usuario nuevo desde terminal?",
            "correct": "useradd",
            "wrongs": ["passwd -l", "mkfs", "route"],
            "explanation": "useradd alta cuentas; luego se define contraseña con passwd.",
        },
        {
            "topicRef": "SI09 Permisos",
            "question": "¿Que significa chmod 755 sobre un directorio?",
            "correct": "Propietario rwx; grupo r-x; otros r-x",
            "wrongs": ["Propietario r--; grupo rwx; otros ---", "Todos con solo escritura", "Permisos especiales SUID en todos"],
            "explanation": "755 otorga control completo al propietario y lectura/ejecucion al resto.",
        },
        {
            "topicRef": "SI09 Permisos",
            "question": "¿Que comando cambia propietario y grupo de un archivo?",
            "correct": "chown",
            "wrongs": ["chmod", "cat", "grep"],
            "explanation": "chown ajusta titularidad; chmod regula permisos.",
        },
        {
            "topicRef": "SI09 Enlaces",
            "question": "¿Que diferencia principal tiene un enlace simbolico frente a uno duro?",
            "correct": "El simbolico apunta por ruta y puede romperse si se mueve el destino",
            "wrongs": ["El duro funciona entre sistemas de archivos remotos siempre", "El simbolico duplica el contenido fisico", "No existe diferencia"],
            "explanation": "Symlink referencia una ruta; hard link comparte inodo en mismo FS.",
        },
        {
            "topicRef": "SI09 Sistemas de ficheros",
            "question": "¿Para que sirve /etc/fstab?",
            "correct": "Definir montajes persistentes de sistemas de archivos",
            "wrongs": ["Guardar claves SSH privadas", "Registrar procesos activos", "Compilar modulos del kernel"],
            "explanation": "fstab indica dispositivos y opciones de montaje al arranque.",
        },
        {
            "topicRef": "SI09 Procesos",
            "question": "¿Que comando muestra procesos en ejecucion en formato dinamico?",
            "correct": "top",
            "wrongs": ["tar", "dd", "nano"],
            "explanation": "top actualiza en tiempo real consumo y estado de procesos.",
        },
        {
            "topicRef": "SI09 Procesos",
            "question": "¿Que señal envia por defecto el comando kill sin parametros extra?",
            "correct": "SIGTERM (15)",
            "wrongs": ["SIGKILL (9)", "SIGHUP (1)", "SIGSTOP (19)"],
            "explanation": "kill usa TERM por defecto para finalizar de forma controlada.",
        },
        {
            "topicRef": "SI09 Programacion de tareas",
            "question": "¿Que utilidad se usa para programar tareas periodicas por usuario en Linux?",
            "correct": "crontab",
            "wrongs": ["ifconfig", "mount", "passwd"],
            "explanation": "crontab define comandos que se ejecutan en franjas temporales repetitivas.",
        },
    ],
    10: [
        {
            "topicRef": "SI10 1.1 Configuracion de la red cableada",
            "question": "¿Que comando moderno muestra direcciones y estado de interfaces en Linux?",
            "correct": "ip addr",
            "wrongs": ["tasklist", "diskpart", "regedit"],
            "explanation": "ip addr forma parte de iproute2 y consulta configuracion de interfaces.",
        },
        {
            "topicRef": "SI10 1.1.3 Ficheros de configuracion",
            "question": "En sistemas Debian clasicos, ¿que fichero se relaciona con configuracion de interfaces persistentes?",
            "correct": "/etc/network/interfaces",
            "wrongs": ["/etc/passwd", "/etc/services.d", "/home/interfaces.conf"],
            "explanation": "Ese archivo define interfaces, metodos y parametros de red en ifupdown.",
        },
        {
            "topicRef": "SI10 DHCP cliente",
            "question": "¿Que utilidad solicita o renueva configuracion IP a un servidor DHCP?",
            "correct": "dhclient",
            "wrongs": ["fsck", "mkinitcpio", "sed"],
            "explanation": "dhclient actua como cliente DHCP para obtener concesiones de red.",
        },
        {
            "topicRef": "SI10 Servicio SSH",
            "question": "¿Que servicio permite administracion remota cifrada en Linux?",
            "correct": "SSH",
            "wrongs": ["Telnet sin cifrar", "FTP anonimo", "TFTP"],
            "explanation": "SSH protege autenticacion y trafico mediante cifrado.",
        },
        {
            "topicRef": "SI10 Comparticion de recursos",
            "question": "¿Que tecnologia se usa para compartir carpetas Linux con clientes Windows en red local?",
            "correct": "Samba",
            "wrongs": ["cron", "syslog", "GRUB"],
            "explanation": "Samba implementa SMB/CIFS para interoperar con entornos Windows.",
        },
        {
            "topicRef": "SI10 Comparticion Linux",
            "question": "¿Que protocolo es habitual para compartir directorios entre sistemas Linux/Unix?",
            "correct": "NFS",
            "wrongs": ["POP3", "RDP", "IMAP"],
            "explanation": "NFS exporta sistemas de archivos en red para clientes Unix-like.",
        },
        {
            "topicRef": "SI10 Resolucion de nombres",
            "question": "¿Que fichero indica servidores DNS de resolucion en muchas distribuciones?",
            "correct": "/etc/resolv.conf",
            "wrongs": ["/etc/shadow", "/var/spool/mail", "/etc/cron.daily"],
            "explanation": "resolv.conf incluye nameserver y otras directivas de resolucion.",
        },
        {
            "topicRef": "SI10 Resolucion local",
            "question": "¿Para que se utiliza el fichero /etc/hosts?",
            "correct": "Mapear nombres a IP localmente sin consultar DNS externo",
            "wrongs": ["Guardar binarios del kernel", "Definir usuarios y grupos", "Configurar particiones de swap"],
            "explanation": "hosts permite resolucion estatica local de nombres.",
        },
        {
            "topicRef": "SI10 Seguridad",
            "question": "¿Que herramienta simplifica reglas de firewall en Ubuntu?",
            "correct": "ufw",
            "wrongs": ["apt-key", "passwd", "cron"],
            "explanation": "ufw gestiona reglas de netfilter con sintaxis simplificada.",
        },
        {
            "topicRef": "SI10 Diagnostico de red",
            "question": "¿Que comando moderno muestra sockets y puertos en escucha?",
            "correct": "ss",
            "wrongs": ["echo", "alias", "uname"],
            "explanation": "ss inspecciona conexiones y puertos, sustituyendo en parte a netstat.",
        },
    ],
}

questions = []
for unit, seeds in seed_data.items():
    if len(seeds) != 10:
        raise ValueError(f"Unit {unit} no tiene 10 semillas")

    q_index = 1
    for seed in seeds:
        for variant in range(4):
            if variant == 0:
                statement = seed["question"]
                explanation = seed["explanation"]
            elif variant == 1:
                statement = f"En relacion con {seed['topicRef']}, selecciona la opcion correcta."
                explanation = seed["explanation"] + " Esta pregunta repasa el mismo concepto en formato contextual."
            elif variant == 2:
                statement = f"Sobre {seed['topicRef']}, indica la afirmacion correcta."
                explanation = seed["explanation"] + " Esta variante cambia el enunciado para reforzar la comprension."
            else:
                statement = f"Marca la opcion correcta segun {seed['topicRef']}."
                explanation = seed["explanation"] + " Esta variante valida el mismo contenido con redaccion alternativa."

            options = [seed["correct"], *seed["wrongs"]]
            rng.shuffle(options)
            correct_index = options.index(seed["correct"])

            questions.append(
                {
                    "id": f"SI{unit:02d}-{q_index:03d}",
                    "unit": unit,
                    "statement": statement,
                    "options": options,
                    "correctIndex": correct_index,
                    "explanation": explanation,
                    "topicRef": seed["topicRef"],
                }
            )
            q_index += 1

if len(questions) != 400:
    raise ValueError("No hay exactamente 400 preguntas")

by_unit = {}
for q in questions:
    by_unit[q["unit"]] = by_unit.get(q["unit"], 0) + 1
    if len(q["options"]) != 4:
        raise ValueError(f"Pregunta {q['id']} no tiene 4 opciones")
    if not 0 <= q["correctIndex"] < 4:
        raise ValueError(f"Pregunta {q['id']} correctIndex invalido")

for unit in range(1, 11):
    if by_unit.get(unit) != 40:
        raise ValueError(f"Unit {unit} no tiene 40 preguntas")

js = "window.SI_UNIT_TITLES = " + json.dumps(unit_titles, ensure_ascii=False, indent=2) + ";\n\n"
js += "window.SI_QUESTIONS = " + json.dumps(questions, ensure_ascii=False, indent=2) + ";\n"

Path("set1/data").mkdir(parents=True, exist_ok=True)
Path("set1/data/questions.js").write_text(js, encoding="utf-8")
print(f"OK: generado set1/data/questions.js con {len(questions)} preguntas")
