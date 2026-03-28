import tkinter as tk
from tkinter import messagebox

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        self.expressao = ""
        self.entrada_txt = ""
        
        self.criar_widgets()
    
    def criar_widgets(self):
        self.entrada = tk.Entry(self.root, font=('Arial', 24), bd=10, insertwidth=2, width=14, borderwidth=4)
        self.entrada.grid(row=0, column=0, columnspan=4)
        
        botoes = [
            ('C', 1, 0), ('/', 1, 1), ('*', 1, 2), ('-', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('+', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('=', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('0', 4, 3),
            ('.', 5, 0)
        ]
        
        for (texto, linha, coluna) in botoes:
            if texto == '=':
                botao = tk.Button(self.root, text=texto, padx=20, pady=20, font=('Arial', 18), 
                                 command=self.calcular)
            elif texto == 'C':
                botao = tk.Button(self.root, text=texto, padx=20, pady=20, font=('Arial', 18), 
                                 command=self.limpar)
            else:
                botao = tk.Button(self.root, text=texto, padx=20, pady=20, font=('Arial', 18), 
                                 command=lambda t=texto: self.clicar(t))
            botao.grid(row=linha, column=coluna, sticky="nsew")
        
        for i in range(6):
            self.root.rowconfigure(i, weight=1)
        for i in range(4):
            self.root.columnconfigure(i, weight=1)
    
    def clicar(self, valor):
        if valor in '+-*/' and self.expressao and self.expressao[-1] in '+-*/':
            return
        self.expressao += valor
        self.atualizar_visor()
    
    def atualizar_visor(self):
        self.entrada.delete(0, tk.END)
        self.entrada.insert(0, self.expressao)
    
    def limpar(self):
        self.expressao = ""
        self.atualizar_visor()
    
    def calcular(self):
        try:
            resultado = str(eval(self.expressao))
            self.entrada.delete(0, tk.END)
            self.entrada.insert(0, resultado)
            self.expressao = resultado
        except ZeroDivisionError:
            messagebox.showerror("Erro", "Divisão por zero!")
            self.limpar()
        except:
            messagebox.showerror("Erro", "Expressão inválida!")
            self.limpar()

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()
