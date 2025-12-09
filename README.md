# Edge Simulator - Simulador de Dispositivos IoT Médicos

## Descripción

Este proyecto es un simulador de dispositivos IoT de borde (edge) que genera y envía datos médicos simulados a través de WebSockets. El simulador está diseñado para emular dispositivos médicos IoT que monitorean signos vitales como frecuencia cardíaca (BPM), saturación de oxígeno (SpO2) y presión arterial.

### Características

- **Conexión WebSocket**: Se conecta a un servidor backend mediante WebSockets
- **Generación de datos simulados**: Crea datos médicos aleatorios para dispositivos IoT
- **Reconexión automática**: Maneja errores de conexión y se reconecta automáticamente
- **Envío periódico**: Envía datos cada 2 segundos al servidor

### Datos Generados

El simulador genera los siguientes datos médicos para cada dispositivo:

- **deviceId**: Identificador del dispositivo (formato: `IOT-00` o `IOT-01`)
- **bpm**: Frecuencia cardíaca (latidos por minuto) - rango: 60-100
- **spo2**: Saturación de oxígeno en sangre (%) - rango: 90-100
- **bpSystolic**: Presión arterial sistólica (mmHg) - rango: 110-130
- **bpDiastolic**: Presión arterial diastólica (mmHg) - rango: 70-90

## Requisitos Previos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)
- Un servidor backend ejecutándose en `ws://localhost:8080/ws/edge`

## Instalación

### 1. Clonar o descargar el proyecto

Si tienes el proyecto en un repositorio, clónalo. De lo contrario, asegúrate de tener el archivo `edge_simulator.py` en tu directorio de trabajo.

### 2. Crear un entorno virtual (recomendado)

```bash
# En Windows
python -m venv venv

# Activar el entorno virtual
# En PowerShell
.\venv\Scripts\Activate.ps1

# En CMD
venv\Scripts\activate.bat
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

O instalar directamente:

```bash
pip install websockets
```

## Ejecución

### 1. Asegúrate de que el servidor backend esté ejecutándose

El simulador se conecta a `ws://localhost:8080/ws/edge`, por lo que necesitas tener un servidor WebSocket ejecutándose en ese endpoint.

### 2. Ejecutar el simulador

```bash
python edge_simulator.py
```

### 3. Verificar la conexión

Si la conexión es exitosa, verás el mensaje:
```
Conectado al backend
```

A continuación, verás los datos que se están generando y enviando:
```
Generando datos para el dispositivo: IOT-00
Enviado: {'deviceId': 'IOT-00', 'bpm': 75, 'spo2': 95, 'bpSystolic': 120, 'bpDiastolic': 80}
```

## Estructura del Proyecto

```
scripts/
├── edge_simulator.py    # Script principal del simulador
├── requirements.txt     # Dependencias del proyecto
├── README.md           # Esta documentación
└── venv/               # Entorno virtual (no incluido en el repositorio)
```

## Configuración

Si necesitas cambiar la configuración del simulador, puedes modificar las siguientes variables en `edge_simulator.py`:

- **URI del servidor**: Línea 9 - `uri = "ws://localhost:8080/ws/edge"`
- **Intervalo de envío**: Línea 33 - `await asyncio.sleep(2)` (segundos)
- **Rangos de datos médicos**: Líneas 25-28 (valores mínimos y máximos)

## Solución de Problemas

### Error de conexión

Si ves el mensaje `❌ Error de conexión`, verifica que:
- El servidor backend esté ejecutándose
- La URL del servidor sea correcta
- El puerto 8080 esté disponible y no bloqueado por el firewall

El simulador intentará reconectarse automáticamente cada 3 segundos.

### Dependencias faltantes

Si obtienes errores de importación, asegúrate de haber instalado todas las dependencias:

```bash
pip install websockets
```

## Notas

- El simulador genera datos aleatorios dentro de rangos médicamente razonables
- Los dispositivos se identifican como `IOT-00` o `IOT-01` de forma aleatoria
- El simulador está diseñado para ejecutarse de forma continua hasta que se detenga manualmente (Ctrl+C)

## Autor

Este proyecto es parte de un sistema de monitoreo médico IoT.

