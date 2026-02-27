import asyncio
import logging
from asyncua import Client

async def main():
    # Configuración del log
    logging.basicConfig(level=logging.INFO)
    
    url = "opc.tcp://127.0.0.1:4840/freeopcua/server/"
    
    async with Client(url=url) as client:
        print(f"Conectado al servidor {url}")
        
        # Obtener el namespace index dinámicamente
        uri = "http://ejemplo.maquina.opcua"
        idx = await client.get_namespace_index(uri)
        
        root = client.nodes.root
        objects = client.nodes.objects
        
        # Buscar la máquina usando el índice obtenido
        maquina = await objects.get_child([f"{idx}:Maquina1"])
        temp_node = await maquina.get_child([f"{idx}:Temperatura"])
        presion_node = await maquina.get_child([f"{idx}:Presion"])
        estado_node = await maquina.get_child([f"{idx}:Estado"])
        
        print("Leyendo valores iniciales...")
        
        for i in range(5):
            val_temp = await temp_node.read_value()
            val_presion = await presion_node.read_value()
            val_estado = await estado_node.read_value()
            
            print(f"Lectura {i+1}:")
            print(f"  - Temperatura: {val_temp:.2f}")
            print(f"  - Presión: {val_presion:.2f}")
            print(f"  - Estado: {val_estado}")
            
            # Ejemplo de escritura: Alternar estado cada 2 lecturas
            if i % 2 == 0:
                nuevo_estado = not val_estado
                print(f"  -> Cambiando estado a: {nuevo_estado}")
                await estado_node.write_value(nuevo_estado)
            
            await asyncio.sleep(2)

if __name__ == "__main__":
    asyncio.run(main())
