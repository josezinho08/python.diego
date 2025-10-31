import tkinter as tk
from tkinter import messagebox
from typing import Optional, List

class Cliente:
    def __init__(self, id: int, nome: str, endereco: str, telefone: str, email: str):
        self.id = id
        self.nome = nome
        self.endereco = endereco
        self.telefone = telefone
        self.email = email

class SistemaClientes:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cadastro de Clientes")
        self.root.geometry("400x300")
       
        # Lista simulada do "banco de dados"
        self.clientes = [
            Cliente(1, "Jose", "Rua Jaguapitã", "42999867", "zedocorte@gmail.com"),
            Cliente(2, "Marcos", "Rua Bento Ribeiro", "42999555", "marquinho@gmail.com"),
            Cliente(3, "Bode", "Rua Andre de geus", "4299974664", "bodedelas@gmail.com"),
            Cliente(4, "Gislaine", "Rua Margarida Kubinski Vaz", "42985656", "gislaine@gmail.com")
        ]
       
        self.inicializar_componentes()
   
    def inicializar_componentes(self):
        # Labels
        self.lbl_id = tk.Label(self.root, text="ID do Cliente:")
        self.lbl_id.grid(row=0, column=0, padx=10, pady=5, sticky="w")
       
        self.lbl_nome = tk.Label(self.root, text="Nome:")
        self.lbl_nome.grid(row=1, column=0, padx=10, pady=5, sticky="w")
       
        self.lbl_endereco = tk.Label(self.root, text="Endereço:")
        self.lbl_endereco.grid(row=2, column=0, padx=10, pady=5, sticky="w")
       
        self.lbl_telefone = tk.Label(self.root, text="Telefone:")
        self.lbl_telefone.grid(row=3, column=0, padx=10, pady=5, sticky="w")
       
        self.lbl_email = tk.Label(self.root, text="Email:")
        self.lbl_email.grid(row=4, column=0, padx=10, pady=5, sticky="w")
       
        # Campos de entrada
        self.entry_id = tk.Entry(self.root, width=30)
        self.entry_id.grid(row=0, column=1, padx=10, pady=5)
       
        self.entry_nome = tk.Entry(self.root, width=30)
        self.entry_nome.grid(row=1, column=1, padx=10, pady=5)
       
        self.entry_endereco = tk.Entry(self.root, width=30)
        self.entry_endereco.grid(row=2, column=1, padx=10, pady=5)
       
        self.entry_telefone = tk.Entry(self.root, width=30)
        self.entry_telefone.grid(row=3, column=1, padx=10, pady=5)
       
        self.entry_email = tk.Entry(self.root, width=30)
        self.entry_email.grid(row=4, column=1, padx=10, pady=5)
       
        # Botões
        self.btn_buscar = tk.Button(self.root, text="Buscar Cliente", command=self.buscar_cliente)
        self.btn_buscar.grid(row=5, column=0, padx=10, pady=10)
       
        self.btn_limpar = tk.Button(self.root, text="Limpar Campos", command=self.limpar_campos)
        self.btn_limpar.grid(row=5, column=1, padx=10, pady=10)
   
    def buscar_cliente(self) -> Optional[Cliente]:
        try:
            id_cliente = int(self.entry_id.get())
            cliente = self.buscar_cliente_banco(id_cliente)
           
            if cliente:
                self.preencher_formulario(cliente)
                messagebox.showinfo("Sucesso", "Cliente encontrado!")
            else:
                messagebox.showwarning("Aviso", "Cliente não encontrado.")
                self.limpar_campos()
           
            return cliente
           
        except ValueError:
            messagebox.showerror("Erro", "ID deve ser um número válido.")
            return None
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro ao buscar cliente: {str(ex)}")
            return None
   
    def preencher_formulario(self, cliente: Cliente):
        self.entry_nome.delete(0, tk.END)
        self.entry_nome.insert(0, cliente.nome)
       
        self.entry_endereco.delete(0, tk.END)
        self.entry_endereco.insert(0, cliente.endereco)
       
        self.entry_telefone.delete(0, tk.END)
        self.entry_telefone.insert(0, cliente.telefone)
       
        self.entry_email.delete(0, tk.END)
        self.entry_email.insert(0, cliente.email)
   
    def buscar_cliente_banco(self, id_cliente: int) -> Optional[Cliente]:
        # Simulação de busca no banco de dados
        for cliente in self.clientes:
            if cliente.id == id_cliente:
                return cliente
        return None
   
    def limpar_campos(self):
        self.entry_id.delete(0, tk.END)
        self.entry_nome.delete(0, tk.END)
        self.entry_endereco.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
   
    def executar(self):
        self.root.mainloop()

# Ponto de entrada do programa
if __name__ == "__main__":
    app = SistemaClientes()
    app.executar()
