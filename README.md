# Sistema de Simulación OPC-UA para Máquinas Industriales

Este proyecto es una implementación básica de un sistema de comunicación industrial utilizando el protocolo **OPC-UA** (Open Platform Communications Unified Architecture). Incluye un servidor que simula una máquina industrial y un cliente que se conecta para monitorear y controlar sus parámetros.

## 🚀 Características

- **Servidor OPC-UA**:
  - Simula una máquina industrial con variables de Temperatura, Presión y Estado.
  - Actualiza automáticamente los valores de temperatura y presión con datos simulados.
  - Permite la lectura y escritura de variables por parte de clientes externos.
- **Cliente OPC-UA**:
  - Conexión automática al servidor.
  - Lectura en tiempo real de los parámetros de la máquina.
  - Funcionalidad de control (cambio de estado de la máquina).

## 🛠️ Requisitos

Para ejecutar este proyecto, necesitas tener instalado Python 3.7+ y las dependencias listadas en `requirements.txt`.

### Instalación de dependencias

```bash
pip install -r requirements.txt
```

## 📂 Estructura del Proyecto

- `opc_server.py`: Código fuente del servidor OPC-UA.
- `opc_client.py`: Código fuente del cliente para pruebas de conexión y lectura.
- `requirements.txt`: Lista de librerías necesarias (`asyncua`).
- `Guia_Sistema_OPCUA.docx`: Documentación detallada del funcionamiento del sistema.

## 🚦 Cómo usar

1. **Inicia el servidor**:
   ```bash
   python opc_server.py
   ```
   El servidor se iniciará en `opc.tcp://127.0.0.1:4840/freeopcua/server/`.

2. **Inicia el cliente**:
   En una nueva terminal, ejecuta:
   ```bash
   python opc_client.py
   ```
   El cliente se conectará, leerá 5 muestras de datos y alternará el estado de la máquina.

## 📝 Documentación Adicional
Para más detalles sobre la arquitectura y el diseño del sistema, consulta el archivo `Guia_Sistema_OPCUA.docx` incluido en este repositorio.
