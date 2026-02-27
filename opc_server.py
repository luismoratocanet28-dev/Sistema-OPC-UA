import asyncio
import random
import logging
from asyncua import Server, ua

async def main():
    # Configuración del log
    logging.basicConfig(level=logging.INFO)
    
    # Inicializar el servidor
    server = Server()
    await server.init()
    
    # Configurar el endpoint
    url = "opc.tcp://127.0.0.1:4840/freeopcua/server/"
    server.set_endpoint(url)
    
    # Configurar el nombre del servidor
    server.set_server_name("Simulador de Maquina Industrial")
    
    # Crear un namespace
    uri = "http://ejemplo.maquina.opcua"
    idx = await server.register_namespace(uri)
    
    # Crear un objeto "Maquina"
    objects = server.nodes.objects
    maquina = await objects.add_object(idx, "Maquina1")
    
    # Añadir variables a la máquina
    temp = await maquina.add_variable(idx, "Temperatura", 25.0)
    presion = await maquina.add_variable(idx, "Presion", 1.0)
    estado = await maquina.add_variable(idx, "Estado", True)
    
    # Hacer las variables escribibles por el cliente
    await temp.set_writable()
    await presion.set_writable()
    await estado.set_writable()
    
    print(f"Servidor OPC-UA iniciado en {url}")
    
    async with server:
        while True:
            # Simular cambios en los datos
            nueva_temp = 20.0 + random.random() * 10.0
            nueva_presion = 0.8 + random.random() * 0.4
            
            await temp.write_value(nueva_temp)
            await presion.write_value(nueva_presion)
            
            val_estado = await estado.get_value()
            
            logging.info(f"Actualización: Temp={nueva_temp:.2f}, Presion={nueva_presion:.2f}, Estado={val_estado}")
            
            await asyncio.sleep(2)

if __name__ == "__main__":
    asyncio.run(main())
