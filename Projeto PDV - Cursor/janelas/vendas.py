import customtkinter as ctk

def janela_vendas():
    janela_venda = ctk.CTkToplevel()
    janela_venda.title("Vendas")
    janela_venda.geometry("1000x600")
    #janela_venda.iconbitmap("icon.ico")

    # Itens da janela
    frame_itens = ctk.CTkFrame(janela_venda, width=200, height=400)
    frame_itens.pack(side="left",pady=10)

    botao_add_produto = ctk.CTkButton(frame_itens, text="Adicionar produto", command=lambda: print("Adicionar produto"))
    botao_add_produto.pack(pady=10)
    
    janela_venda.mainloop()

janela_vendas()