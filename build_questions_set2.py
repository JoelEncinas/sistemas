from __future__ import annotations

import json
import random
from pathlib import Path

rng = random.Random(20260523)

unit_titles = {
    1: "Unidad 01 - Elementos funcionales de una computadora",
    2: "Unidad 02 - Representacion de la informacion",
    3: "Unidad 03 - Fundamentos de sistemas operativos",
    4: "Unidad 04 - Maquinas virtuales y contenedores",
    5: "Unidad 05 - Administracion de Linux (Partes 1 y 2)",
    6: "Unidad 06 - Administracion de Windows",
    7: "Unidad 07 - Hardware",
    8: "Unidad 08 - Montaje y reparacion de computadoras",
    9: "Unidad 09 - Backups",
    10: "Unidad 10 - Imagenes de disco",
    11: "Unidad 11 - Redes de computadoras",
}

seed_data = {
    1: [
        {
            "topicRef": "U01 Placa base",
            "question": "Que componente conecta CPU, RAM y dispositivos internos en un mismo sistema?",
            "correct": "La placa base",
            "wrongs": ["La fuente de alimentacion", "La tarjeta de red", "El monitor"],
            "explanation": "La placa base integra buses y conectores para coordinar componentes.",
        },
        {
            "topicRef": "U01 CPU",
            "question": "Cual es la funcion principal de la CPU?",
            "correct": "Ejecutar instrucciones y coordinar procesos",
            "wrongs": ["Guardar copias de seguridad", "Convertir corriente alterna a continua", "Mostrar imagen en pantalla"],
            "explanation": "La CPU interpreta instrucciones y gestiona la ejecucion del sistema.",
        },
        {
            "topicRef": "U01 Memoria RAM",
            "question": "Que propiedad define mejor la memoria RAM?",
            "correct": "Es volatil y pierde datos al apagar el equipo",
            "wrongs": ["Es una memoria permanente como un SSD", "Solo almacena firmware", "No puede leerse por la CPU"],
            "explanation": "La RAM necesita energia para mantener su contenido.",
        },
        {
            "topicRef": "U01 Cache",
            "question": "Para que sirve la memoria cache del procesador?",
            "correct": "Reducir la latencia de acceso a datos frecuentes",
            "wrongs": ["Aumentar la capacidad del disco", "Encriptar el trafico de red", "Sustituir la memoria virtual"],
            "explanation": "La cache acerca datos usados frecuentemente al nucleo de CPU.",
        },
        {
            "topicRef": "U01 Fuente de alimentacion",
            "question": "Que hace la fuente de alimentacion de un PC?",
            "correct": "Convierte corriente alterna en corriente continua utilizable",
            "wrongs": ["Enruta paquetes IP", "Gestiona permisos de usuario", "Refrigera el procesador activamente"],
            "explanation": "La PSU transforma la energia para alimentar componentes internos.",
        },
        {
            "topicRef": "U01 Buses",
            "question": "Que suele indicar el ancho de bus de datos?",
            "correct": "Cuantos bits pueden transferirse en paralelo",
            "wrongs": ["La temperatura maxima de CPU", "La velocidad del ventilador", "El numero de particiones del disco"],
            "explanation": "El ancho del bus condiciona el volumen de datos por ciclo.",
        },
        {
            "topicRef": "U01 GPU",
            "question": "Que tarea realiza principalmente una GPU?",
            "correct": "Procesar graficos y calculo paralelo especifico",
            "wrongs": ["Administrar cuentas de usuario", "Montar sistemas de archivos", "Cifrar todo el disco por defecto"],
            "explanation": "La GPU acelera renderizado y operaciones masivas paralelas.",
        },
        {
            "topicRef": "U01 BIOS/UEFI",
            "question": "Que accion realiza BIOS/UEFI al iniciar el equipo?",
            "correct": "Comprobar y preparar hardware basico antes del arranque",
            "wrongs": ["Desfragmentar automaticamente el SSD", "Clonar el disco del sistema", "Asignar IP publica al router"],
            "explanation": "BIOS/UEFI ejecuta POST y entrega el control al cargador de arranque.",
        },
        {
            "topicRef": "U01 Almacenamiento",
            "question": "Que ventaja tiene un SSD frente a un HDD mecanico?",
            "correct": "No tiene partes moviles y ofrece menor latencia",
            "wrongs": ["Consume siempre mas energia", "Es incompatible con sistemas operativos modernos", "No puede almacenar SO"],
            "explanation": "El acceso electronico del SSD reduce tiempos de lectura y escritura.",
        },
        {
            "topicRef": "U01 Perifericos",
            "question": "Cual de estos dispositivos es de entrada?",
            "correct": "Teclado",
            "wrongs": ["Impresora", "Altavoz", "Proyector"],
            "explanation": "El teclado envia datos del usuario al sistema.",
        },
    ],
    2: [
        {
            "topicRef": "U02 Unidad minima",
            "question": "Cual es la unidad minima de informacion digital?",
            "correct": "Bit",
            "wrongs": ["Byte", "Nibble", "Palabra de 32 bits"],
            "explanation": "El bit solo puede valer 0 o 1.",
        },
        {
            "topicRef": "U02 Byte",
            "question": "A cuantos bits equivale un byte?",
            "correct": "8 bits",
            "wrongs": ["4 bits", "10 bits", "16 bits"],
            "explanation": "Por convencion, 1 byte son 8 bits.",
        },
        {
            "topicRef": "U02 Sistema binario",
            "question": "Que base usa el sistema numerico binario?",
            "correct": "Base 2",
            "wrongs": ["Base 8", "Base 10", "Base 16"],
            "explanation": "En binario solo existen los digitos 0 y 1.",
        },
        {
            "topicRef": "U02 Hexadecimal",
            "question": "Que simbolos adicionales usa hexadecimal ademas de 0-9?",
            "correct": "Letras A-F",
            "wrongs": ["Letras G-L", "Solo signos matematicos", "No usa letras"],
            "explanation": "Hexadecimal representa valores 10-15 con A-F.",
        },
        {
            "topicRef": "U02 Codificacion",
            "question": "Que caracteriza a Unicode frente a ASCII clasico?",
            "correct": "Permite representar muchos mas caracteres de distintos idiomas",
            "wrongs": ["Solo admite mayusculas latinas", "No usa bits para almacenar texto", "Es exclusivo de imagenes"],
            "explanation": "Unicode amplia el repertorio de simbolos mas alla de ASCII.",
        },
        {
            "topicRef": "U02 Medidas",
            "question": "En contexto binario tradicional, a cuantos bytes suele equivaler 1 KB?",
            "correct": "1024 bytes",
            "wrongs": ["100 bytes", "1000 bytes", "2048 bytes"],
            "explanation": "En muchos temarios tecnicos, KB binario se toma como 1024 bytes.",
        },
        {
            "topicRef": "U02 Enteros con signo",
            "question": "Que tecnica se usa comunmente para representar enteros negativos?",
            "correct": "Complemento a dos",
            "wrongs": ["Codigo Gray", "Paridad impar", "Compresion Huffman"],
            "explanation": "El complemento a dos simplifica la aritmetica binaria con signo.",
        },
        {
            "topicRef": "U02 Compresion",
            "question": "Cual es el objetivo principal de la compresion de datos?",
            "correct": "Reducir el tamano de almacenamiento o transmision",
            "wrongs": ["Aumentar la frecuencia de CPU", "Eliminar metadatos siempre", "Evitar cualquier checksum"],
            "explanation": "Comprimir permite usar menos espacio y ancho de banda.",
        },
        {
            "topicRef": "U02 Compresion sin perdida",
            "question": "Que define a una compresion sin perdida?",
            "correct": "Permite recuperar exactamente los datos originales",
            "wrongs": ["Siempre elimina informacion visual", "Solo funciona en audio", "No puede descomprimirse"],
            "explanation": "Sin perdida significa reconstruccion exacta tras descomprimir.",
        },
        {
            "topicRef": "U02 Integridad",
            "question": "Para que se usa una suma de comprobacion (checksum)?",
            "correct": "Detectar alteraciones o errores en los datos",
            "wrongs": ["Cifrar el contenido automaticamente", "Aumentar la resolucion de imagen", "Crear usuarios del sistema"],
            "explanation": "Checksum compara huellas para verificar integridad.",
        },
    ],
    3: [
        {
            "topicRef": "U03 Kernel",
            "question": "Que es el kernel de un sistema operativo?",
            "correct": "El nucleo que gestiona hardware y recursos principales",
            "wrongs": ["Una app de oficina", "Una utilidad de backup unicamente", "Un protocolo de red"],
            "explanation": "El kernel media entre software y hardware.",
        },
        {
            "topicRef": "U03 Procesos",
            "question": "Como se define un proceso?",
            "correct": "Un programa en ejecucion con su contexto",
            "wrongs": ["Un archivo comprimido", "Un controlador de impresora", "Una particion del disco"],
            "explanation": "Proceso implica estado, memoria y recursos asociados.",
        },
        {
            "topicRef": "U03 Hilos",
            "question": "Que es un hilo (thread) dentro de un proceso?",
            "correct": "Una unidad de ejecucion ligera que comparte memoria del proceso",
            "wrongs": ["Un usuario del sistema", "Una unidad de disco", "Un tipo de firewall"],
            "explanation": "Los hilos permiten concurrencia dentro de un mismo proceso.",
        },
        {
            "topicRef": "U03 Multitarea",
            "question": "Que permite la multitarea en un sistema operativo?",
            "correct": "Ejecutar varios procesos de forma concurrente",
            "wrongs": ["Usar solo una aplicacion por sesion", "Eliminar el scheduler", "Desactivar memoria virtual"],
            "explanation": "La CPU alterna tiempo entre procesos para dar concurrencia.",
        },
        {
            "topicRef": "U03 Planificacion",
            "question": "Que funcion cumple el planificador de CPU?",
            "correct": "Decidir que proceso se ejecuta y durante cuanto tiempo",
            "wrongs": ["Asignar direcciones MAC", "Crear particiones automaticamente", "Gestionar temperatura del chasis"],
            "explanation": "El scheduler define turnos de ejecucion segun politicas.",
        },
        {
            "topicRef": "U03 Sistema de archivos",
            "question": "Que hace un sistema de archivos?",
            "correct": "Organiza y gestiona almacenamiento de archivos y directorios",
            "wrongs": ["Controla cifrado TLS de red", "Reemplaza la fuente de alimentacion", "Administra DNS"],
            "explanation": "Define estructura, metadatos y operaciones sobre archivos.",
        },
        {
            "topicRef": "U03 Permisos",
            "question": "Por que existen permisos de acceso en el SO?",
            "correct": "Para limitar acciones segun usuario o rol",
            "wrongs": ["Para mejorar resolucion de pantalla", "Para desactivar logs", "Para convertir HDD en SSD"],
            "explanation": "Permisos protegen datos y reducen riesgo de uso indebido.",
        },
        {
            "topicRef": "U03 Memoria virtual",
            "question": "Que describe mejor la memoria virtual?",
            "correct": "Uso de disco como apoyo para ampliar memoria util aparente",
            "wrongs": ["Unicamente memoria cache L1", "Memoria grafica dedicada", "Un bus de expansion"],
            "explanation": "Permite ejecutar cargas mayores que la RAM fisica disponible.",
        },
        {
            "topicRef": "U03 Drivers",
            "question": "Para que sirve un driver en el sistema operativo?",
            "correct": "Permitir comunicacion entre SO y hardware especifico",
            "wrongs": ["Comprimir todos los archivos", "Actualizar BIOS sin control", "Crear snapshots de contenedores"],
            "explanation": "El driver traduce operaciones generales a comandos de dispositivo.",
        },
        {
            "topicRef": "U03 Shell",
            "question": "Que es una shell del sistema operativo?",
            "correct": "Interfaz de comandos para interactuar con el sistema",
            "wrongs": ["Una placa de expansion", "Una memoria no volatil", "Un protocolo de backup"],
            "explanation": "La shell ejecuta ordenes y scripts de administracion.",
        },
    ],
    4: [
        {
            "topicRef": "U04 Hipervisor tipo 1",
            "question": "Donde se ejecuta un hipervisor tipo 1?",
            "correct": "Directamente sobre el hardware",
            "wrongs": ["Dentro de un navegador web", "Sobre una base de datos", "Dentro de una impresora"],
            "explanation": "Tipo 1 no requiere SO anfitrion intermedio.",
        },
        {
            "topicRef": "U04 Hipervisor tipo 2",
            "question": "Que caracteriza a un hipervisor tipo 2?",
            "correct": "Corre como aplicacion sobre un sistema operativo anfitrion",
            "wrongs": ["Reemplaza fisicamente la RAM", "No puede crear VMs", "Solo funciona sin disco"],
            "explanation": "Tipo 2 depende de un host OS para operar.",
        },
        {
            "topicRef": "U04 Maquinas virtuales",
            "question": "Que incluye una maquina virtual completa?",
            "correct": "Su propio sistema operativo invitado",
            "wrongs": ["Solo binarios del usuario sin kernel", "Unicamente reglas de firewall", "Solo una base de datos"],
            "explanation": "Cada VM ejecuta su propio SO sobre hardware virtual.",
        },
        {
            "topicRef": "U04 Contenedores",
            "question": "Que comparten normalmente los contenedores Linux?",
            "correct": "El kernel del host",
            "wrongs": ["La BIOS fisica del equipo remoto", "Una sola cuenta de usuario global", "La misma direccion IP publica"],
            "explanation": "Los contenedores aislan procesos pero comparten kernel.",
        },
        {
            "topicRef": "U04 Snapshots",
            "question": "Para que sirve un snapshot de VM?",
            "correct": "Guardar un punto de estado para volver atras si hace falta",
            "wrongs": ["Aumentar nucleos fisicos de CPU", "Duplicar ancho de banda ISP", "Reparar automaticamente hardware danado"],
            "explanation": "Snapshot conserva estado de disco/memoria segun configuracion.",
        },
        {
            "topicRef": "U04 Imagenes",
            "question": "Que es una imagen base en contenedores?",
            "correct": "Plantilla reutilizable para crear instancias",
            "wrongs": ["Un backup de router", "Una licencia de software", "Una tabla de enrutamiento"],
            "explanation": "Las imagenes encapsulan capas de software versionables.",
        },
        {
            "topicRef": "U04 Orquestacion",
            "question": "Que problema resuelve la orquestacion de contenedores?",
            "correct": "Despliegue y gestion automatizada de multiples contenedores",
            "wrongs": ["Edicion manual de binarios en caliente", "Sustitucion de DNS local", "Defragmentacion de SSD"],
            "explanation": "La orquestacion coordina escala, red, estado y recuperacion.",
        },
        {
            "topicRef": "U04 Aislamiento",
            "question": "Que ventaja aporta la virtualizacion en pruebas?",
            "correct": "Aislar entornos para evitar afectar el sistema anfitrion",
            "wrongs": ["Eliminar totalmente el consumo de RAM", "Hacer imposible cualquier fallo", "Evitar usar sistema operativo"],
            "explanation": "El aislamiento reduce riesgo en cambios y pruebas.",
        },
        {
            "topicRef": "U04 Recursos",
            "question": "Que permite limitar CPU y RAM en contenedores?",
            "correct": "Controlar consumo y evitar que un servicio monopolice recursos",
            "wrongs": ["Aumentar velocidad del disco fisico", "Cambiar direccion MAC del switch", "Crear usuarios del dominio"],
            "explanation": "Las cuotas mejoran estabilidad multi-servicio en un host compartido.",
        },
        {
            "topicRef": "U04 Casos de uso",
            "question": "Que escenario es comun para una VM?",
            "correct": "Probar un sistema operativo distinto sin tocar el host",
            "wrongs": ["Reemplazar cableado Ethernet", "Medir consumo electrico del edificio", "Modificar firmware de todos los routers"],
            "explanation": "Las VMs permiten laboratorios aislados y repetibles.",
        },
    ],
    5: [
        {
            "topicRef": "U05 Sistema de archivos",
            "question": "Cual es el directorio raiz en Linux?",
            "correct": "/",
            "wrongs": ["C:\\", "/rootfs.ini", "D:\\"],
            "explanation": "Toda la jerarquia de Linux cuelga de '/'.",
        },
        {
            "topicRef": "U05 Home de usuarios",
            "question": "Donde se encuentran normalmente los directorios personales de usuarios?",
            "correct": "/home",
            "wrongs": ["/srv/bin", "/opt/users.db", "/kernel"],
            "explanation": "/home aloja perfiles de usuario no privilegiado.",
        },
        {
            "topicRef": "U05 Permisos",
            "question": "Que comando cambia permisos de archivos en Linux?",
            "correct": "chmod",
            "wrongs": ["chown", "passwd", "mount"],
            "explanation": "chmod ajusta bits de lectura, escritura y ejecucion.",
        },
        {
            "topicRef": "U05 Propiedad",
            "question": "Que comando cambia propietario y grupo de un archivo?",
            "correct": "chown",
            "wrongs": ["chmod", "grep", "tar"],
            "explanation": "chown modifica titularidad de archivos y carpetas.",
        },
        {
            "topicRef": "U05 Paquetes",
            "question": "Que herramienta es habitual para instalar paquetes en Ubuntu?",
            "correct": "apt",
            "wrongs": ["regedit", "diskpart", "msiexec"],
            "explanation": "apt gestiona instalacion, actualizacion y eliminacion de paquetes.",
        },
        {
            "topicRef": "U05 Servicios",
            "question": "Que utilidad administra servicios en sistemas con systemd?",
            "correct": "systemctl",
            "wrongs": ["ifconfigd", "pkgadmin", "fstabctl"],
            "explanation": "systemctl inicia, para y habilita servicios.",
        },
        {
            "topicRef": "U05 Logs",
            "question": "Que comando consulta logs del sistema en entornos systemd?",
            "correct": "journalctl",
            "wrongs": ["mkfs", "fdisk", "usermod"],
            "explanation": "journalctl lee registros del journal del sistema.",
        },
        {
            "topicRef": "U05 Texto y filtros",
            "question": "Que comando se usa para buscar patrones dentro de texto?",
            "correct": "grep",
            "wrongs": ["mv", "ping", "uptime"],
            "explanation": "grep filtra lineas que coinciden con un patron.",
        },
        {
            "topicRef": "U05 Acceso remoto",
            "question": "Que protocolo se usa para administrar Linux de forma cifrada a distancia?",
            "correct": "SSH",
            "wrongs": ["Telnet plano", "FTP anonimo", "SMB v1 sin cifrado"],
            "explanation": "SSH protege canal remoto con cifrado y autenticacion.",
        },
        {
            "topicRef": "U05 Tareas programadas",
            "question": "Que herramienta programa tareas periodicas por usuario?",
            "correct": "crontab",
            "wrongs": ["passwd", "uname", "hostnamectl"],
            "explanation": "crontab define trabajos temporizados en Linux.",
        },
    ],
    6: [
        {
            "topicRef": "U06 Consola MMC",
            "question": "Que consola agrupa herramientas administrativas en Windows?",
            "correct": "MMC (Microsoft Management Console)",
            "wrongs": ["Paint", "Bloc de notas", "Reproductor multimedia"],
            "explanation": "MMC hospeda complementos de administracion del sistema.",
        },
        {
            "topicRef": "U06 Usuarios locales",
            "question": "Donde se gestionan usuarios y grupos locales?",
            "correct": "Usuarios y grupos locales",
            "wrongs": ["Editor de video", "Visor de fotos", "Mapa de caracteres"],
            "explanation": "Ese complemento permite altas, bajas y membresias.",
        },
        {
            "topicRef": "U06 Directivas",
            "question": "Que utilidad configura directivas de grupo local?",
            "correct": "gpedit.msc",
            "wrongs": ["dxdiag.exe", "calc.exe", "notepad.exe"],
            "explanation": "gpedit administra politicas de equipo y usuario.",
        },
        {
            "topicRef": "U06 Eventos",
            "question": "Que herramienta muestra registros de errores y auditorias?",
            "correct": "Visor de eventos",
            "wrongs": ["Monitor de color", "Administrador de fuentes", "Grabadora de sonidos"],
            "explanation": "Event Viewer centraliza eventos de sistema y aplicaciones.",
        },
        {
            "topicRef": "U06 Programacion",
            "question": "Que se usa para lanzar tareas automaticamente en Windows?",
            "correct": "Programador de tareas",
            "wrongs": ["Administrador de discos", "Consola de juegos", "Panel de impresoras solamente"],
            "explanation": "Task Scheduler ejecuta trabajos por tiempo o evento.",
        },
        {
            "topicRef": "U06 NTFS",
            "question": "Que sistema de archivos soporta ACL y permisos avanzados en Windows?",
            "correct": "NTFS",
            "wrongs": ["ext4", "FAT12", "ISO9660"],
            "explanation": "NTFS permite control granular de seguridad.",
        },
        {
            "topicRef": "U06 PowerShell",
            "question": "Que entorno de automatizacion se usa ampliamente en administracion Windows moderna?",
            "correct": "PowerShell",
            "wrongs": ["BIOS Setup", "Taskbar", "Screen Saver"],
            "explanation": "PowerShell combina shell y lenguaje de scripting orientado a objetos.",
        },
        {
            "topicRef": "U06 Firewall",
            "question": "Cual es la funcion principal del firewall de Windows?",
            "correct": "Filtrar trafico entrante y saliente segun reglas",
            "wrongs": ["Crear cuentas de correo", "Clonar discos automaticamente", "Controlar velocidad de ventiladores"],
            "explanation": "El firewall aplica politicas de acceso a red.",
        },
        {
            "topicRef": "U06 Servicios",
            "question": "Que implica un servicio con inicio automatico?",
            "correct": "Se inicia con el arranque del sistema",
            "wrongs": ["Nunca puede detenerse", "Solo se ejecuta en modo seguro", "Solo arranca si hay internet"],
            "explanation": "Automatico inicia el servicio sin accion manual al arrancar.",
        },
        {
            "topicRef": "U06 Recuperacion",
            "question": "Para que sirve un punto de restauracion?",
            "correct": "Volver a configuraciones previas del sistema",
            "wrongs": ["Aumentar memoria fisica", "Reparar hardware roto", "Cambiar IP del proveedor"],
            "explanation": "Facilita revertir cambios de software conflictivos.",
        },
    ],
    7: [
        {
            "topicRef": "U07 Chipset",
            "question": "Que papel tiene el chipset en una placa base?",
            "correct": "Coordinar comunicaciones entre CPU, memoria y perifericos",
            "wrongs": ["Mostrar video por HDMI", "Guardar backups incrementales", "Ejecutar scripts del usuario"],
            "explanation": "El chipset conecta y arbitra distintos subsistemas.",
        },
        {
            "topicRef": "U07 RAM",
            "question": "Que describe mejor a la memoria DDR de generaciones recientes?",
            "correct": "Mayor ancho de banda y mejoras de eficiencia frente a versiones antiguas",
            "wrongs": ["Es no volatil por diseno", "Sustituye completamente la CPU", "Solo funciona en portatiles antiguos"],
            "explanation": "Las nuevas generaciones de DDR mejoran rendimiento y consumo.",
        },
        {
            "topicRef": "U07 PCIe",
            "question": "Para que se usa un slot PCI Express?",
            "correct": "Conectar tarjetas de expansion de alta velocidad",
            "wrongs": ["Montar directorios de red", "Crear usuarios del sistema", "Configurar DNS local"],
            "explanation": "PCIe se usa en GPU, NICs, capturadoras y otras tarjetas.",
        },
        {
            "topicRef": "U07 Interfaces de almacenamiento",
            "question": "Que interfaz es comun para discos duros y SSD SATA?",
            "correct": "SATA",
            "wrongs": ["PS/2", "VGA", "RS-232"],
            "explanation": "SATA es estandar para almacenamiento interno en muchos equipos.",
        },
        {
            "topicRef": "U07 Diagnostico de discos",
            "question": "Que tecnologia monitoriza estado de salud de discos?",
            "correct": "SMART",
            "wrongs": ["DHCP", "SNMP", "NAT"],
            "explanation": "SMART expone metricas predictivas y eventos de fallo.",
        },
        {
            "topicRef": "U07 RAID",
            "question": "Que ofrece RAID 1 de forma principal?",
            "correct": "Redundancia por espejo",
            "wrongs": ["Maxima capacidad sin copias", "Cifrado obligatorio", "Balanceo de correo"],
            "explanation": "RAID 1 replica datos en dos discos para tolerancia a fallos.",
        },
        {
            "topicRef": "U07 Refrigeracion",
            "question": "Para que sirve la pasta termica entre CPU y disipador?",
            "correct": "Mejorar transferencia de calor",
            "wrongs": ["Aumentar voltaje de RAM", "Aislar completamente el calor", "Sustituir ventiladores"],
            "explanation": "Rellena microimperfecciones y mejora contacto termico.",
        },
        {
            "topicRef": "U07 Fuente",
            "question": "Que criterio importa al elegir una fuente de alimentacion?",
            "correct": "Potencia y calidad adecuadas a la carga del equipo",
            "wrongs": ["Solo el color del cableado", "Que no tenga conectores PCIe", "Que emita mas calor"],
            "explanation": "Una PSU correcta evita inestabilidad y problemas de energia.",
        },
        {
            "topicRef": "U07 Factor de forma",
            "question": "Que relacion tiene el factor de forma ATX/mATX?",
            "correct": "Define tamano y compatibilidad fisica de placa y caja",
            "wrongs": ["Configura permisos de usuarios", "Establece cifrado Wi-Fi", "Sustituye la BIOS"],
            "explanation": "El formato determina montaje fisico y distribucion de conectores.",
        },
        {
            "topicRef": "U07 Rendimiento",
            "question": "Que significa un cuello de botella de hardware?",
            "correct": "Un componente limita el rendimiento global del sistema",
            "wrongs": ["Fallo del cable de red siempre", "Error de licencia de software", "Incompatibilidad de teclado"],
            "explanation": "El componente mas lento condiciona el rendimiento final.",
        },
    ],
    8: [
        {
            "topicRef": "U08 Seguridad ESD",
            "question": "Que medida reduce riesgo de descarga electrostatica al montar un PC?",
            "correct": "Usar pulsera antiestatica conectada a tierra",
            "wrongs": ["Trabajar sobre moqueta sintetica", "Tocar pines con manos humedas", "Desconectar ventiladores"],
            "explanation": "La pulsera antiestatica evita danos en componentes sensibles.",
        },
        {
            "topicRef": "U08 Seguridad electrica",
            "question": "Antes de manipular hardware interno, que debe hacerse?",
            "correct": "Apagar y desconectar completamente la alimentacion",
            "wrongs": ["Activar modo suspension", "Dejar el equipo cargando", "Abrir primero la fuente de alimentacion"],
            "explanation": "Cortar energia previene riesgos electricos y danos.",
        },
        {
            "topicRef": "U08 POST",
            "question": "Para que sirven los codigos de pitidos del POST?",
            "correct": "Indicar posibles fallos de hardware durante arranque",
            "wrongs": ["Medir velocidad de internet", "Sincronizar hora con NTP", "Actualizar antivirus"],
            "explanation": "Los beeps orientan diagnostico cuando no hay salida de video.",
        },
        {
            "topicRef": "U08 Mantenimiento",
            "question": "Que efecto tiene limpiar polvo en disipadores y ventiladores?",
            "correct": "Mejora flujo de aire y control termico",
            "wrongs": ["Aumenta ruido por defecto", "Reduce capacidad de RAM", "Deshabilita puertos USB"],
            "explanation": "Menos polvo suele implicar menos temperatura y mas estabilidad.",
        },
        {
            "topicRef": "U08 Diagnostico RAM",
            "question": "Ante un no arranque intermitente, que prueba simple con RAM es comun?",
            "correct": "Recolocar modulos y probar uno a uno",
            "wrongs": ["Formatear todos los discos primero", "Cambiar monitor por uno 4K", "Editar fichero hosts"],
            "explanation": "Reseat y prueba individual ayuda a aislar modulos defectuosos.",
        },
        {
            "topicRef": "U08 Pasta termica",
            "question": "Como debe aplicarse la pasta termica en montaje normal?",
            "correct": "En capa pequena y uniforme, sin excesos",
            "wrongs": ["Cubriendo toda la placa base", "Solo en los conectores RAM", "En las aspas del ventilador"],
            "explanation": "Exceso de pasta puede empeorar la disipacion o ensuciar componentes.",
        },
        {
            "topicRef": "U08 Cableado",
            "question": "Por que importa ordenar el cableado interno?",
            "correct": "Facilita flujo de aire y mantenimiento",
            "wrongs": ["Aumenta frecuencia del procesador", "Elimina necesidad de ventiladores", "Duplica el ancho de banda RAM"],
            "explanation": "Menos obstrucciones mejora refrigeracion y acceso tecnico.",
        },
        {
            "topicRef": "U08 Prevencion",
            "question": "Que accion es recomendable antes de una reparacion importante?",
            "correct": "Hacer copia de seguridad de datos",
            "wrongs": ["Desactivar todas las cuentas", "Borrar la tabla de particiones", "Actualizar BIOS sin comprobar modelo"],
            "explanation": "La copia previa protege informacion ante errores durante reparacion.",
        },
        {
            "topicRef": "U08 Herramientas",
            "question": "Que herramienta sirve para comprobar tensiones basicas de una PSU?",
            "correct": "Multimetro",
            "wrongs": ["Crimpadora RJ45", "Calibrador de monitor", "Lector de tarjetas SD"],
            "explanation": "El multimetro permite medir voltajes de salida de la fuente.",
        },
        {
            "topicRef": "U08 Firmware",
            "question": "Cuando se recomienda actualizar BIOS/UEFI?",
            "correct": "Cuando hay una mejora necesaria y procedimiento validado",
            "wrongs": ["Siempre cada semana", "Solo para cambiar fondo de pantalla", "Nunca bajo ningun caso"],
            "explanation": "Actualizar firmware requiere criterio por el riesgo que implica.",
        },
    ],
    9: [
        {
            "topicRef": "U09 Full backup",
            "question": "Que realiza una copia de seguridad completa?",
            "correct": "Copia todos los datos seleccionados",
            "wrongs": ["Solo cambios del ultimo dia", "Solo metadatos sin contenido", "Solo archivos temporales"],
            "explanation": "El full backup captura todo el conjunto definido.",
        },
        {
            "topicRef": "U09 Incremental",
            "question": "Que guarda una copia incremental?",
            "correct": "Cambios desde la ultima copia, sea completa o incremental",
            "wrongs": ["Todo el sistema siempre", "Solo cambios desde la ultima diferencial", "Solo archivos de sistema"],
            "explanation": "Incremental minimiza volumen diario de backup.",
        },
        {
            "topicRef": "U09 Diferencial",
            "question": "Que guarda una copia diferencial?",
            "correct": "Cambios desde la ultima copia completa",
            "wrongs": ["Cambios desde la ultima incremental", "Solo archivos multimedia", "Particiones de arranque unicamente"],
            "explanation": "Cada diferencial crece hasta la siguiente copia completa.",
        },
        {
            "topicRef": "U09 Regla 3-2-1",
            "question": "Que propone la regla 3-2-1 de backup?",
            "correct": "3 copias, 2 soportes distintos, 1 copia fuera del sitio",
            "wrongs": ["3 usuarios admin, 2 discos, 1 red", "3 nubes privadas, 2 CPU, 1 NAS", "3 cifrados, 2 routers, 1 switch"],
            "explanation": "3-2-1 mejora resiliencia ante fallos locales o desastres.",
        },
        {
            "topicRef": "U09 RPO",
            "question": "Que representa el RPO?",
            "correct": "La maxima perdida de datos aceptable en el tiempo",
            "wrongs": ["Tiempo total de arranque de BIOS", "Rendimiento medio del disco", "Numero de copias completas al mes"],
            "explanation": "RPO define cuanto dato se puede perder tras incidente.",
        },
        {
            "topicRef": "U09 RTO",
            "question": "Que representa el RTO?",
            "correct": "Tiempo objetivo para recuperar servicio tras incidencia",
            "wrongs": ["Tamano maximo de cada backup", "Numero de usuarios concurrentes", "Tiempo de vida de una bateria CMOS"],
            "explanation": "RTO mide rapidez necesaria de recuperacion.",
        },
        {
            "topicRef": "U09 Verificacion",
            "question": "Por que es importante probar restauraciones periodicamente?",
            "correct": "Para validar que las copias realmente se pueden recuperar",
            "wrongs": ["Para borrar backups antiguos siempre", "Para aumentar latencia de red", "Para desactivar el cifrado"],
            "explanation": "Una copia no probada puede fallar cuando mas se necesita.",
        },
        {
            "topicRef": "U09 Offsite",
            "question": "Que ventaja tiene almacenar una copia fuera de la oficina?",
            "correct": "Protegerse ante robos, incendios o desastres locales",
            "wrongs": ["Reducir uso de RAM", "Evitar uso de contrasenas", "Eliminar necesidad de versionado"],
            "explanation": "Offsite reduce riesgo de perdida total por evento local.",
        },
        {
            "topicRef": "U09 Cifrado",
            "question": "Que aporta cifrar copias de seguridad?",
            "correct": "Confidencialidad de datos en reposo y transporte",
            "wrongs": ["Compresion obligatoria sin perdida", "Duplicar espacio de almacenamiento", "Eliminar permisos de acceso"],
            "explanation": "El cifrado protege datos sensibles en caso de fuga o robo.",
        },
        {
            "topicRef": "U09 Versionado",
            "question": "Que beneficio da el versionado de backups?",
            "correct": "Recuperar estados anteriores, incluso antes de corrupciones o ransomware",
            "wrongs": ["Aumentar frecuencia de CPU", "Evitar checksum de archivos", "Sustituir autenticacion multifactor"],
            "explanation": "Tener versiones historicas amplia opciones de recuperacion.",
        },
    ],
    10: [
        {
            "topicRef": "U10 Concepto",
            "question": "Que es una imagen de disco?",
            "correct": "Una copia estructurada del contenido de un disco o particion",
            "wrongs": ["Unicamente una captura de pantalla", "Un fichero de audio comprimido", "Una tabla DNS"],
            "explanation": "La imagen permite restaurar datos y estructura del soporte.",
        },
        {
            "topicRef": "U10 Formato ISO",
            "question": "Para que se usa comunmente un archivo ISO?",
            "correct": "Distribuir imagenes de medios opticos o instalacion",
            "wrongs": ["Guardar claves SSH privadas", "Reemplazar memoria RAM", "Definir usuarios del dominio"],
            "explanation": "ISO encapsula contenido de CD/DVD y medios instalables.",
        },
        {
            "topicRef": "U10 Clonado",
            "question": "Que describe mejor clonar un disco?",
            "correct": "Duplicar su contenido hacia otro destino",
            "wrongs": ["Solo copiar carpetas publicas", "Cambiar el firmware del SSD", "Actualizar controladores de red"],
            "explanation": "Clonado replica datos, y a menudo, estructura de particiones.",
        },
        {
            "topicRef": "U10 Integridad",
            "question": "Que se usa para verificar integridad de una imagen descargada?",
            "correct": "Hash o checksum (por ejemplo SHA-256)",
            "wrongs": ["Frecuencia de la memoria RAM", "Version de DirectX", "Direccion MAC del equipo"],
            "explanation": "Comparar hash detecta corrupciones o alteraciones.",
        },
        {
            "topicRef": "U10 Compresion",
            "question": "Que ventaja ofrece comprimir imagenes de disco?",
            "correct": "Reducir espacio ocupado en almacenamiento",
            "wrongs": ["Aumentar automaticamente los nucleos CPU", "Eliminar necesidad de restauracion", "Crear redundancia RAID"],
            "explanation": "La compresion optimiza el uso de espacio para respaldos.",
        },
        {
            "topicRef": "U10 Imagen incremental",
            "question": "Que guarda una imagen incremental de disco?",
            "correct": "Cambios respecto a una imagen base previa",
            "wrongs": ["Siempre todo el disco completo", "Solo los sectores vacios", "Solo archivos temporales"],
            "explanation": "Reduce tiempo y tamano de nuevas copias.",
        },
        {
            "topicRef": "U10 Medio de rescate",
            "question": "Para que sirve un medio de rescate arrancable?",
            "correct": "Restaurar imagenes cuando el sistema principal no inicia",
            "wrongs": ["Aumentar memoria VRAM", "Configurar cuentas de correo", "Desactivar UEFI permanentemente"],
            "explanation": "Permite recuperacion fuera del sistema instalado.",
        },
        {
            "topicRef": "U10 Montaje de imagen",
            "question": "Que permite montar una imagen de disco?",
            "correct": "Acceder a sus archivos sin restaurar todo el sistema",
            "wrongs": ["Convertir HDD en GPU", "Ejecutar BIOS remota", "Reemplazar particion swap automaticamente"],
            "explanation": "Montar facilita extraer archivos puntuales.",
        },
        {
            "topicRef": "U10 Restauracion",
            "question": "Que condicion debe revisarse antes de restaurar una imagen?",
            "correct": "Compatibilidad del destino y riesgo de sobrescritura de datos",
            "wrongs": ["Color del escritorio", "Resolucion del raton", "Idioma del navegador"],
            "explanation": "Restaurar puede borrar datos existentes en el destino.",
        },
        {
            "topicRef": "U10 Estrategia",
            "question": "Que diferencia principal hay entre imagen de disco y copia por archivos?",
            "correct": "La imagen puede capturar estructura completa de particiones y arranque",
            "wrongs": ["La copia por archivos no puede incluir carpetas", "La imagen no puede comprimirse", "No existe diferencia real"],
            "explanation": "La imagen es mas completa para recuperacion bare-metal.",
        },
    ],
    11: [
        {
            "topicRef": "U11 Modelo OSI",
            "question": "Cuantas capas tiene el modelo OSI?",
            "correct": "7 capas",
            "wrongs": ["4 capas", "5 capas", "9 capas"],
            "explanation": "OSI organiza funciones de red en siete niveles.",
        },
        {
            "topicRef": "U11 TCP/UDP",
            "question": "Que protocolo prioriza fiabilidad con control de entrega y orden?",
            "correct": "TCP",
            "wrongs": ["UDP", "ICMP", "ARP"],
            "explanation": "TCP confirma recepcion y reordena segmentos si es necesario.",
        },
        {
            "topicRef": "U11 Direccionamiento",
            "question": "Que identifica una direccion IP en una red?",
            "correct": "Un host o interfaz dentro del entorno IP",
            "wrongs": ["El numero de serie del disco", "El usuario administrador local", "La version del firmware BIOS"],
            "explanation": "La IP localiza origen/destino en comunicaciones de red.",
        },
        {
            "topicRef": "U11 Subredes",
            "question": "Para que sirve la mascara de subred?",
            "correct": "Separar parte de red y parte de host",
            "wrongs": ["Cifrar contrasenas de usuarios", "Aumentar cache de CPU", "Configurar velocidad del ventilador"],
            "explanation": "La mascara define el alcance de la red local.",
        },
        {
            "topicRef": "U11 Gateway",
            "question": "Que funcion cumple la puerta de enlace predeterminada?",
            "correct": "Enviar trafico hacia redes externas",
            "wrongs": ["Asignar permisos NTFS", "Actualizar controladores USB", "Montar imagenes ISO"],
            "explanation": "El gateway permite salir de la subred local.",
        },
        {
            "topicRef": "U11 DHCP",
            "question": "Que aporta un servidor DHCP en una LAN?",
            "correct": "Asignacion automatica de parametros IP",
            "wrongs": ["Compresion de archivos", "Clonado de discos", "Gestion de permisos Linux"],
            "explanation": "DHCP reduce configuracion manual en clientes.",
        },
        {
            "topicRef": "U11 DNS",
            "question": "Que hace el servicio DNS?",
            "correct": "Resuelve nombres de dominio a direcciones IP",
            "wrongs": ["Encripta discos locales", "Gestiona arranque UEFI", "Controla temperatura de CPU"],
            "explanation": "DNS traduce nombres legibles a destinos IP.",
        },
        {
            "topicRef": "U11 Switching",
            "question": "Que criterio usa principalmente un switch de capa 2 para reenviar tramas?",
            "correct": "Direcciones MAC",
            "wrongs": ["Nombres DNS", "Usuarios del sistema", "Version del navegador"],
            "explanation": "El switch aprende y consulta tabla MAC para conmutar trafico.",
        },
        {
            "topicRef": "U11 Routing",
            "question": "Que equipo enruta paquetes entre redes distintas?",
            "correct": "Router",
            "wrongs": ["Hub pasivo", "Teclado USB", "Fuente ATX"],
            "explanation": "El router opera en capa de red y conecta subredes.",
        },
        {
            "topicRef": "U11 Wi-Fi seguro",
            "question": "Que estandar de seguridad Wi-Fi es preferible frente a opciones antiguas?",
            "correct": "WPA2/WPA3",
            "wrongs": ["WEP abierto", "Sin contrasena y SSID oculto", "FTP anonimo"],
            "explanation": "WPA2 y WPA3 aportan mejores mecanismos criptograficos.",
        },
    ],
}


def build_questions():
    questions = []
    for unit, seeds in seed_data.items():
        if len(seeds) != 10:
            raise ValueError(f"Unidad {unit} no tiene 10 semillas")

        q_index = 1
        for seed in seeds:
            for variant in range(4):
                if variant == 0:
                    statement = seed["question"]
                    explanation = seed["explanation"]
                elif variant == 1:
                    statement = f"En relacion con {seed['topicRef']}, selecciona la opcion correcta."
                    explanation = seed["explanation"] + " Esta variante refuerza el mismo concepto desde contexto de unidad."
                elif variant == 2:
                    statement = f"Sobre {seed['topicRef']}, indica la afirmacion correcta."
                    explanation = seed["explanation"] + " Esta variante amplia la practica con redaccion distinta."
                else:
                    statement = f"Marca la opcion correcta segun {seed['topicRef']}."
                    explanation = seed["explanation"] + " Esta variante comprueba el mismo objetivo con otro enunciado."

                options = [seed["correct"], *seed["wrongs"]]
                rng.shuffle(options)
                correct_index = options.index(seed["correct"])

                questions.append(
                    {
                        "id": f"S2U{unit:02d}-{q_index:03d}",
                        "unit": unit,
                        "statement": statement,
                        "options": options,
                        "correctIndex": correct_index,
                        "explanation": explanation,
                        "topicRef": seed["topicRef"],
                    }
                )
                q_index += 1

    if len(questions) != 440:
        raise ValueError("Set 2 no contiene 440 preguntas")

    by_unit = {}
    for q in questions:
        by_unit[q["unit"]] = by_unit.get(q["unit"], 0) + 1
        if len(q["options"]) != 4:
            raise ValueError(f"{q['id']} no tiene 4 opciones")
        if len(set(q["options"])) != 4:
            raise ValueError(f"{q['id']} contiene opciones repetidas")
        if not 0 <= q["correctIndex"] < 4:
            raise ValueError(f"{q['id']} correctIndex fuera de rango")

    for unit in range(1, 12):
        if by_unit.get(unit) != 40:
            raise ValueError(f"Unidad {unit} no tiene 40 preguntas")

    return questions


def main():
    questions = build_questions()
    js = "window.SI_UNIT_TITLES = " + json.dumps(unit_titles, ensure_ascii=False, indent=2) + ";\n\n"
    js += "window.SI_QUESTIONS = " + json.dumps(questions, ensure_ascii=False, indent=2) + ";\n"

    out = Path("set2/data/questions.js")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(js, encoding="utf-8")
    print(f"OK: generado {out} con {len(questions)} preguntas")


if __name__ == "__main__":
    main()
