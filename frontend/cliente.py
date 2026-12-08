#Cliente assincron simples

import asyncio
import httpx
BASE_URL = "http://localhost:8000"

async def listarTarefas(cliente:httpx.AsyncClient):
    """Requisição para listar todas as tarefas da API"""
   
    """
    req=  httpx.get(f"{BASE_URL}/tarefas")
    if req.status_code == 200:
        return req.json()
    else:
        req.raise_for_status()
         """
    
    requisicao=await cliente.get("/tarefas")
    if requisicao.status_code == 200:
        return requisicao.json()
    else:
        requisicao.raise_for_status()
        
async def listarTarefa(cliente:httpx.AsyncClient,idTarefa):
    """Requisição para listar uma tarefa com base no seu ID da API"""       
        
    req=await cliente.get(f"/tarefas/{idTarefa}")
    if req.status_code == 200:
        return req.json()
    else:
        req.raise_for_status()

async def criarTarefa(cliente:httpx.AsyncClient,tarefa):
    """Requisição para criar uma tarefa e enviar para a API"""

    req=await cliente.post(f"/tarefas",json=tarefa)
    if req.status_code == 201:
        return req.json()
    else:
        req.raise_for_status()
        
async def editarTarefa(cliente:httpx.AsyncClient,tarefa):
    """Requisição para editar uma tarefa e enviar para a API"""  
    
    req = await cliente.put(f"/tarefas/{tarefa["id"]}",json=tarefa)
    if req.status_code ==200:
        return req.json()
    else:
        req.raise_for_status()

async def deletarTarefa(cliente:httpx.AsyncClient,id_tarefa):
    """Requisicao para deletar uma tarefa que esta na API"""
    req = await cliente.delete(f"/tarefas/{id_tarefa}")
    if req.status_code == 200:
        return None
    else:
        req.raise_for_status()

async def main():
    # Um único cliente reaproveita ligações (mais eficiente)
    async with httpx.AsyncClient(base_url=BASE_URL,timeout=10) as client:
        while True:  
            try:
                opcao=int(input("\n1. Listar tarefas\n2. Listar Tarefa por ID\n3. Adicionar Tarefa\n4. Actualizar Tarefa\n5. Remover tarefa por ID\n0. Exit\n:"))
                match opcao:
                    case 0:
                        break
                    case 1:
                        tarefas= await listarTarefas(client)
                        print(f"{tarefas}")
                        
                    case 2:
                        idTarefa=int(input("Digite o ID da tarefa: "))
                        if idTarefa >0:
                            tarefa= await listarTarefa(client,idTarefa)
                            print(f"{tarefa}")
                    
                    case 3:
                        # Estrutura da tarefa: 
                        """{"id": 6,
                            "titulo": "Curso de Windows 10",
                            "descricao": "Curso de Instalação, Help Desk, backup",
                            "concluida": false
                        } """
                        
                        titulo = input("Digite o titulo: ")
                        descricao = input("Digite a descricao: ")
                        status = int(input("Digite o status (0 ou 1): "))
                        tarefa=dict({"titulo":titulo,"descricao":descricao,"concluida":status})
                        tarefa=await criarTarefa(client,tarefa)

                    case 4:
                        idTarefa=int(input("Digite o ID: "))
                        titulo = input("Digite o titulo: ")
                        descricao = input("Digite a descricao: ")
                        status = int(input("Digite o status (0 ou 1): "))
                        tarefa=dict({"id":idTarefa,"titulo":titulo,"descricao":descricao,"concluida":status})
                        tarefa=await editarTarefa(client,tarefa)

                    case 5:
                        idTarefa=int(input("Digite o ID: "))
                        resposta=await deletarTarefa(client,idTarefa)
                            
                    case __:
                        print("Você escolheu uma opção inválida!")

            
            except httpx.HTTPStatusError as e:
                print(f"Erro HTTP {e.response.status_code}: {e.response.text}")
            except httpx.RequestError as e:
                print(f"Erro de ligação: {e}")

#r=httpx.get(f"{BASE_URL}/tarefas")
#print(r.json())

#print(listarTarefas())
asyncio.run(main())