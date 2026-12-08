#Cliente assincron simples

import asyncio
import httpx
BASE_URL = "http://localhost:8000"

async def listarTarefas(cliente:httpx.AsyncClient):
    """Requisição para listar todas as tarefas da API"""
    
    requisicao=await cliente.get("/tarefas")
    if requisicao.status_code == 200:
        return requisicao.json()
    else:
        requisicao.raise_for_status()
        

async def main():
    # Um único cliente reaproveita ligações (mais eficiente)
    async with httpx.AsyncClient(base_url=BASE_URL,timeout=10) as client:
        
        try:
            tarefas= await listarTarefas(client)
            print(f"{tarefas}")
            
        except httpx.HTTPStatusError as e:
            print(f"Erro HTTP {e.response.status_code}: {e.response.text}")
        except httpx.RequestError as e:
            print(f"Erro de ligação: {e}")

asyncio.run(main())