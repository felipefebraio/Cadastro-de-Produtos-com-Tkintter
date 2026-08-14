import tkinter as tk

janela = tk.Tk()
janela.title("Cadastro de produtos")
janela.geometry("600x600")

categoria = tk.StringVar(janela)
categoria.set("Casa")
menu = tk.OptionMenu(janela, categoria, "Casa", "Eletronico", "Automotivo", "Pet", "Outro")
menu.grid(row=1, column=1)

nome = tk.Label(janela, text ="Digite o nome do produto: ")
nome.grid(row = 2, column = 0)
ent_no = tk.Entry(janela)
ent_no.grid(row = 2, column = 1)

valor = tk.Label(janela, text="Digite o valor do produto: ")
valor.grid(row=3, column=0)
ent_val = tk.Entry(janela)
ent_val.grid(row = 3, column = 1)

quantidade = tk.Label(janela, text="Digite a quantidade deste produto: ")
quantidade.grid(row=4, column=0)
ent_quant = tk.Entry(janela)
ent_quant.grid(row=4, column=1)

produto = []

def add_produto():
    cat = categoria.get()
    match cat:
        case "Casa":
            margem = 30
        case "Eletronico":
            margem = 20
        case "Automotivo":
            margem = 17
        case "Pet":
            margem = 22
        case _:
            margem = 25

    texto_nome = ent_no.get()
    ent_no.delete(0, tk.END)
    try:
        preço = float(ent_val.get())
        ent_val.delete(0, tk.END)
        quant = int(ent_quant.get())
        ent_quant.delete(0, tk.END)
    except ValueError:
        print("Valor ou quantidade inválido!")
        return
    if texto_nome == "" :
        print("Digite o nome do produto!")
    else :
        produto.append({"nome" : texto_nome, "preço" : preço , "quant" : quant})
        lista.insert(tk.END, f"{texto_nome} - {preço:.2f} - {quant} un. - {cat} (margem sugerida: {margem}%)")
    print(produto)

bt_add = tk.Button(janela, text="Adicionar produto", command = add_produto)
bt_add.grid(row=5, column=1)

def rem_produto():
    selec = lista.curselection()
    if not selec:
        print("selecione um produto para remover!")
        return
    indice = selec[0]
    lista.delete(indice)
    produto.pop(indice)
    print(produto)

bt_rem = tk.Button(janela, text="Remover produto", command=rem_produto)
bt_rem.grid(row=5, column=2)

lista = tk.Listbox(janela, width=60, height=10)
lista.grid(row=7, column=1, columnspan=2)

        
janela.mainloop()