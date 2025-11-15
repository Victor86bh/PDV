# app.pyArquivo principal do projeto


import customtkinter as ctk
#from janelas.vendas import abrir_janela_vendas

janela = ctk.CTk()

#configurações da janela
janela.title("BLESS IMPORTADOS PDV")
janela.geometry("1000x600")
#janela.resizable(False, False)
janela.iconbitmap("icon.ico")
#janela.set_appearance_mode("dark")
#janela.theme_color_mode("blue")


# Itens da janela

# Criando um frame para os botões
frame_botoes = ctk.CTkFrame(janela, width=200, height=400)
frame_botoes.pack(side="left",pady=10)

botao_vendas = ctk.CTkButton(frame_botoes, text="Iniciar uma venda", command=lambda: print("Iniciar uma venda"))
botao_vendas.pack(pady=10)

botao_produtos = ctk.CTkButton(frame_botoes, text="Produtos", command=lambda: print("Produtos"))
botao_produtos.pack(pady=10)

botao_clientes = ctk.CTkButton(frame_botoes, text="Clientes", command=lambda: print("Clientes"))
botao_clientes.pack(pady=10)



# Última linha para manter a janela aberta em loop
janela.mainloop()