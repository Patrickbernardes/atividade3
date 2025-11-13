import tkinter as tk
from tkinter import ttk, messagebox


def calcular_imc(peso, altura_cm):
    try:
        altura_m = altura_cm / 100

        if peso <= 0 or altura_m <= 0:
            return "Dados Inválidos", "Insira valores positivos para Peso e Altura."

        imc = peso / (altura_m ** 2)

        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif 18.5 <= imc < 25.0:
            classificacao = "Peso normal"
        elif 25.0 <= imc < 30.0:
            classificacao = "Sobrepeso"
        elif 30.0 <= imc < 35.0:
            classificacao = "Obesidade Grau I"
        elif 35.0 <= imc < 40.0:
            classificacao = "Obesidade Grau II"
        else:
            classificacao = "Obesidade Grau III (Mórbida)"

        return f"{imc:.2f}", classificacao

    except ZeroDivisionError:
        return "Erro", "Altura não pode ser zero."
    except Exception:
        return "Erro", "Verifique os dados inseridos."


def on_calcular():
    try:
        nome = entry_nome.get()
        endereco = entry_endereco.get()
        peso = float(entry_peso.get().replace(',', '.'))
        altura_cm = float(entry_altura.get().replace(',', '.'))

        imc_valor, classificacao = calcular_imc(peso, altura_cm)

        text_resultado.config(state=tk.NORMAL)
        text_resultado.delete('1.0', tk.END)

        if "Erro" in imc_valor or "Dados Inválidos" in imc_valor:
            text_resultado.insert(tk.END, f"ERRO:\n{classificacao}")
        else:
            resultado_texto = (
                f"Paciente: {nome}\n"
                f"Endereço: {endereco}\n"
                f"--- CÁLCULO ---\n"
                f"IMC: {imc_valor}\n"
                f"Situação: {classificacao}"
            )
            text_resultado.insert(tk.END, resultado_texto)

        text_resultado.config(state=tk.DISABLED)

    except ValueError:
        messagebox.showerror("Erro de Entrada", "Insira valores numéricos válidos para Peso e Altura.")
    except Exception as e:
        messagebox.showerror("Erro Desconhecido", f"Ocorreu um erro: {e}")


def on_reiniciar():
    entry_nome.delete(0, tk.END)
    entry_endereco.delete(0, tk.END)
    entry_altura.delete(0, tk.END)
    entry_peso.delete(0, tk.END)

    text_resultado.config(state=tk.NORMAL)
    text_resultado.delete('1.0', tk.END)
    text_resultado.insert(tk.END, "Aguardando cálculo...")
    text_resultado.config(state=tk.DISABLED)

    entry_nome.focus()


def on_sair():
    if messagebox.askyesno("Sair", "Tem certeza que deseja sair?"):
        root.quit()


root = tk.Tk()
root.title("Cálculo do IMC - Índice de Massa Corporal")
root.geometry("500x550")

style = ttk.Style(root)

main_frame = ttk.Frame(root, padding="10 10 10 10")
main_frame.pack(fill=tk.BOTH, expand=True)

label_titulo = ttk.Label(main_frame,
                         text="**CÁLCULO DO IMC**",
                         font=("Helvetica", 16, "bold"))
label_titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

ttk.Label(main_frame, text="Nome do paciente:").grid(row=1, column=0, sticky=tk.W, pady=5)
entry_nome = ttk.Entry(main_frame, width=40)
entry_nome.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)

ttk.Label(main_frame, text="Endereço completo:").grid(row=2, column=0, sticky=tk.W, pady=5)
entry_endereco = ttk.Entry(main_frame, width=40)
entry_endereco.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)

ttk.Label(main_frame, text="Altura (cm):").grid(row=3, column=0, sticky=tk.W, pady=5)
entry_altura = ttk.Entry(main_frame, width=40)
entry_altura.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)

ttk.Label(main_frame, text="Peso (kg):").grid(row=4, column=0, sticky=tk.W, pady=5)
entry_peso = ttk.Entry(main_frame, width=40)
entry_peso.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)

ttk.Separator(main_frame, orient='horizontal').grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=15)

ttk.Label(main_frame, text="RESULTADO", font=("Helvetica", 12, "bold")).grid(row=6, column=0, columnspan=2,
                                                                             pady=(0, 10))

text_resultado = tk.Text(main_frame, height=10, width=55, state=tk.DISABLED, font=("Consolas", 10))
text_resultado.grid(row=7, column=0, columnspan=2, pady=10)

text_resultado.config(state=tk.NORMAL)
text_resultado.insert(tk.END, "Aguardando cálculo...")
text_resultado.config(state=tk.DISABLED)

ttk.Separator(main_frame, orient='horizontal').grid(row=8, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=15)

button_frame = ttk.Frame(main_frame)
button_frame.grid(row=9, column=0, columnspan=2, pady=10)

ttk.Button(button_frame, text="CALCULAR", command=on_calcular).pack(side=tk.LEFT, padx=10)
ttk.Button(button_frame, text="REINICIAR", command=on_reiniciar).pack(side=tk.LEFT, padx=10)
ttk.Button(button_frame, text="SAIR", command=on_sair).pack(side=tk.LEFT, padx=10)

main_frame.grid_columnconfigure(1, weight=1)

if __name__ == "__main__":
    root.mainloop()