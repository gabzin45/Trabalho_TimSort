import tkinter as tk
from time import perf_counter


# ==========================================================
# ALGORITMO TIM SORT
# ==========================================================

RUN = 4


# ---------------- TIM SORT: INSERTION SORT ----------------
def _insertion_sort(values: list[int], left: int, right: int) -> None:
    """Ordena o intervalo values[left:right] com insertion sort."""
    for index in range(left + 1, right):
        current = values[index]
        position = index - 1

        while position >= left and values[position] > current:
            values[position + 1] = values[position]
            position -= 1

        values[position + 1] = current


# ---------------- TIM SORT: INTERCALACAO ------------------
def _merge(values: list[int], left: int, middle: int, right: int) -> None:
    """Intercala dois subarrays ordenados: [left:middle] e [middle:right]."""
    left_part = values[left:middle]
    right_part = values[middle:right]

    left_idx = 0
    right_idx = 0
    merged_idx = left

    while left_idx < len(left_part) and right_idx < len(right_part):
        if left_part[left_idx] <= right_part[right_idx]:
            values[merged_idx] = left_part[left_idx]
            left_idx += 1
        else:
            values[merged_idx] = right_part[right_idx]
            right_idx += 1
        merged_idx += 1

    while left_idx < len(left_part):
        values[merged_idx] = left_part[left_idx]
        left_idx += 1
        merged_idx += 1

    while right_idx < len(right_part):
        values[merged_idx] = right_part[right_idx]
        right_idx += 1
        merged_idx += 1


# ---------------- TIM SORT: CONTROLE PRINCIPAL -----------
def tim_sort(values: list[int]) -> list[int]:
    """Ordena a lista no lugar usando TimSort simplificado e a retorna."""
    size = len(values)
    if size <= 1:
        return values

    for start in range(0, size, RUN):
        end = min(start + RUN, size)
        _insertion_sort(values, start, end)

    run_size = RUN
    while run_size < size:
        for left in range(0, size, 2 * run_size):
            middle = min(left + run_size, size)
            right = min(left + 2 * run_size, size)

            if middle < right:
                _merge(values, left, middle, right)

        run_size *= 2

    return values


# ==========================================================
# INTERFACE GRAFICA (TKINTER)
# ==========================================================

def iniciar_interface() -> None:
    cores = {
        "fundo": "#0b1120",
        "painel": "#151f32",
        "campo": "#0f172a",
        "borda": "#26354d",
        "destaque": "#2dd4bf",
        "destaque_hover": "#14b8a6",
        "texto": "#f1f5f9",
        "texto_sutil": "#9aa9bd",
        "erro": "#fda4af",
    }

    # ----------------- CONFIGURACAO DA JANELA -----------------
    janela = tk.Tk()
    janela.title("TimSort Lab | Ordenação interativa")
    janela.geometry("860x760")
    janela.minsize(700, 700)
    janela.configure(bg=cores["fundo"])

    # ----------------- COMPONENTES AUXILIARES -----------------
    def criar_texto(pai, texto, tamanho, cor, peso="normal"):
        return tk.Label(
            pai,
            text=texto,
            font=("Segoe UI", tamanho, peso),
            fg=cor,
            bg=pai.cget("bg"),
            anchor="w",
        )

    def criar_painel(pai):
        return tk.Frame(
            pai,
            bg=cores["painel"],
            highlightbackground=cores["borda"],
            highlightthickness=1,
        )

    def definir_saida(texto):
        area_resultado.configure(state="normal")
        area_resultado.delete("1.0", "end")
        area_resultado.insert("1.0", texto)
        area_resultado.configure(state="disabled")

    # ----------------- ACAO: ORDENAR NUMEROS ------------------
    def ordenar():
        # Interface gráfica: leitura e validação da entrada.
        entrada = campo_numeros.get("1.0", "end").strip()
        if not entrada:
            mensagem.set("Digite ao menos um número inteiro.")
            mensagem_label.configure(fg=cores["erro"])
            return

        try:
            numeros = [int(item) for item in entrada.replace(",", " ").split()]
        except ValueError:
            mensagem.set("Entrada inválida. Use apenas números inteiros.")
            mensagem_label.configure(fg=cores["erro"])
            return

        if not numeros:
            mensagem.set("Digite ao menos um número inteiro.")
            mensagem_label.configure(fg=cores["erro"])
            return

        # Integração com o Tim Sort: copia os dados, executa e mede o tempo.
        lista_ordenacao = numeros.copy()
        inicio = perf_counter()
        ordenados = tim_sort(lista_ordenacao)
        duracao = (perf_counter() - inicio) * 1000

        # Interface gráfica: atualização dos resultados.
        definir_saida(", ".join(str(numero) for numero in ordenados))
        total.set(str(len(numeros)))
        tempo.set(f"{duracao:.3f} ms")
        mensagem.set("Ordenação concluída com sucesso.")
        mensagem_label.configure(fg=cores["destaque"])

    # ----------------- ACOES DOS BOTOES AUXILIARES ------------
    def usar_exemplo():
        campo_numeros.delete("1.0", "end")
        campo_numeros.insert("1.0", "42, 7, 19, -3, 7, 0, 25, 11")
        campo_numeros.focus_set()

    def limpar():
        campo_numeros.delete("1.0", "end")
        definir_saida("O resultado da ordenação aparecerá aqui.")
        total.set("-")
        tempo.set("-")
        mensagem.set("Separe os números por vírgula ou espaço.")
        mensagem_label.configure(fg=cores["texto_sutil"])
        campo_numeros.focus_set()

    # ----------------- CONSTRUCAO: CABECALHO -------------------
    cabecalho = tk.Frame(janela, bg=cores["painel"])
    cabecalho.pack(fill="x")
    cabecalho_interno = tk.Frame(cabecalho, bg=cores["painel"])
    cabecalho_interno.pack(fill="x", padx=42, pady=28)

    criar_texto(
        cabecalho_interno,
        "TIMSORT  /  LABORATÓRIO DE ORDENAÇÃO",
        10,
        cores["destaque"],
        "bold",
    ).pack(anchor="w")
    criar_texto(
        cabecalho_interno,
        "Ordene números. Entenda o algoritmo.",
        24,
        cores["texto"],
        "bold",
    ).pack(anchor="w", pady=(8, 4))
    criar_texto(
        cabecalho_interno,
        "Uma demonstração visual e simples do TimSort em Python.",
        11,
        cores["texto_sutil"],
    ).pack(anchor="w")

    # ----------------- CONSTRUCAO: AREA DE ENTRADA ------------
    conteudo = tk.Frame(janela, bg=cores["fundo"])
    conteudo.pack(fill="both", expand=True, padx=42, pady=26)

    painel_entrada = criar_painel(conteudo)
    painel_entrada.pack(fill="x")
    entrada_interna = tk.Frame(painel_entrada, bg=cores["painel"])
    entrada_interna.pack(fill="x", padx=22, pady=20)

    criar_texto(
        entrada_interna, "01  /  SEUS NÚMEROS", 10, cores["destaque"], "bold"
    ).pack(anchor="w")
    criar_texto(
        entrada_interna,
        "Digite inteiros separados por vírgula ou espaço",
        12,
        cores["texto"],
        "bold",
    ).pack(anchor="w", pady=(12, 8))

    campo_numeros = tk.Text(
        entrada_interna,
        height=3,
        wrap="word",
        font=("Consolas", 12),
        bg=cores["campo"],
        fg=cores["texto"],
        insertbackground=cores["destaque"],
        relief="flat",
        highlightthickness=1,
        highlightbackground=cores["borda"],
        highlightcolor=cores["destaque"],
        padx=10,
        pady=9,
    )
    campo_numeros.pack(fill="x")

    botoes = tk.Frame(entrada_interna, bg=cores["painel"])
    botoes.pack(fill="x", pady=(14, 4))
    tk.Button(
        botoes,
        text="Ordenar números",
        command=ordenar,
        font=("Segoe UI", 10, "bold"),
        bg=cores["destaque"],
        fg=cores["fundo"],
        activebackground=cores["destaque_hover"],
        activeforeground=cores["fundo"],
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=9,
    ).pack(side="left")
    tk.Button(
        botoes,
        text="Usar exemplo",
        command=usar_exemplo,
        font=("Segoe UI", 10),
        bg=cores["campo"],
        fg=cores["texto"],
        activebackground=cores["borda"],
        activeforeground=cores["texto"],
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=9,
    ).pack(side="left", padx=(10, 0))
    tk.Button(
        botoes,
        text="Limpar",
        command=limpar,
        font=("Segoe UI", 10),
        bg=cores["painel"],
        fg=cores["texto_sutil"],
        activebackground=cores["borda"],
        activeforeground=cores["texto"],
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=9,
    ).pack(side="right")

    mensagem = tk.StringVar(value="Separe os números por vírgula ou espaço.")
    mensagem_label = tk.Label(
        entrada_interna,
        textvariable=mensagem,
        font=("Segoe UI", 9),
        fg=cores["texto_sutil"],
        bg=cores["painel"],
        anchor="w",
    )
    mensagem_label.pack(fill="x", pady=(8, 0))

    # ----------------- CONSTRUCAO: AREA DE RESULTADO ----------
    painel_resultado = criar_painel(conteudo)
    painel_resultado.pack(fill="both", expand=True, pady=(18, 0))
    resultado_interno = tk.Frame(painel_resultado, bg=cores["painel"])
    resultado_interno.pack(fill="both", expand=True, padx=22, pady=20)

    criar_texto(
        resultado_interno, "02  /  RESULTADO", 10, cores["destaque"], "bold"
    ).pack(anchor="w")
    criar_texto(
        resultado_interno,
        "Lista em ordem crescente",
        12,
        cores["texto"],
        "bold",
    ).pack(anchor="w", pady=(12, 8))

    area_resultado_frame = tk.Frame(resultado_interno, bg=cores["campo"])
    area_resultado_frame.pack(fill="both", expand=True)
    area_resultado = tk.Text(
        area_resultado_frame,
        height=5,
        wrap="word",
        font=("Consolas", 12),
        bg=cores["campo"],
        fg=cores["texto"],
        insertbackground=cores["destaque"],
        relief="flat",
        padx=12,
        pady=12,
        state="disabled",
    )
    barra_resultado = tk.Scrollbar(
        area_resultado_frame,
        command=area_resultado.yview,
        bg=cores["painel"],
        troughcolor=cores["campo"],
        relief="flat",
        activebackground=cores["destaque"],
    )
    area_resultado.configure(yscrollcommand=barra_resultado.set)
    area_resultado.pack(side="left", fill="both", expand=True)
    barra_resultado.pack(side="right", fill="y")
    definir_saida("O resultado da ordenação aparecerá aqui.")

    estatisticas = tk.Frame(resultado_interno, bg=cores["painel"])
    estatisticas.pack(fill="x", pady=(14, 0))
    estatisticas.columnconfigure(0, weight=1)
    estatisticas.columnconfigure(1, weight=1)
    total = tk.StringVar(value="-")
    tempo = tk.StringVar(value="-")

    for coluna, titulo, valor in (
        (0, "NÚMEROS PROCESSADOS", total),
        (1, "TEMPO DE ORDENAÇÃO", tempo),
    ):
        cartao = tk.Frame(
            estatisticas,
            bg=cores["campo"],
            highlightbackground=cores["borda"],
            highlightthickness=1,
        )
        cartao.grid(
            row=0,
            column=coluna,
            sticky="ew",
            padx=(0, 8) if coluna == 0 else (8, 0),
        )
        tk.Label(
            cartao,
            text=titulo,
            font=("Segoe UI", 8, "bold"),
            fg=cores["texto_sutil"],
            bg=cores["campo"],
        ).pack(anchor="w", padx=12, pady=(10, 2))
        tk.Label(
            cartao,
            textvariable=valor,
            font=("Segoe UI", 15, "bold"),
            fg=cores["texto"],
            bg=cores["campo"],
        ).pack(anchor="w", padx=12, pady=(0, 10))

    # ----------------- CONSTRUCAO: RODAPE E EVENTOS ----------
    criar_texto(
        conteudo,
        "Versão didática: insertion sort em blocos pequenos + intercalação.",
        9,
        cores["texto_sutil"],
    ).pack(anchor="w", pady=(14, 0))

    janela.bind("<Control-Return>", lambda evento: ordenar())
    campo_numeros.focus_set()
    janela.mainloop()


# ==========================================================
# EXECUCAO PRINCIPAL
# ==========================================================
if __name__ == "__main__":
    iniciar_interface()