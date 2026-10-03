 A validar:    
O Pipeline da Recuperação Reversa  
text  
\[Texto Modificado\] ──\> Reconstrução das Posições ──\> Extração Topológica (H1) ──\> Recomposição dos Bits ──\> Decifragem (AEAD)

Use o código com cuidado.  
1\. Sincronização Posicional (Onde estão os dados?)  
O decodificador recebe o documento de texto modificado e o identificador do documento (`doc_id`). Utilizando a mesma chave secreta (`key`), o algoritmo:

* Varre o texto e mapeia todos os caracteres válidos presentes.  
* Expande a chave através do **HKDF-Expand (HMAC-SHA256)** usando o `doc_id` como Sal.  
* Executa o mesmo algoritmo de embaralhamento estruturado (*Fisher-Yates*) para recalcular as **exatas posições físicas** que foram selecionadas no momento da ocultação.

2\. Extração da Assinatura de Persistência (O que os pixels dizem?)  
Para cada posição física identificada, o decodificador isola a matriz de pixels do caractere (a janela 3×3).

* Ele aplica o algoritmo de **Filtração Cubical** sobre essa janela local isolada.  
* O algoritmo monitora o supernível dos pixels para encontrar o intervalo de persistência \[𝑡nascimento,𝑡morte) da classe homológica   
* H1cap H sub 1  
* 𝐻1 (o microburaco).

3\. Decisão Euclidiana/Métrica (Qual bit isso representa?)  
Com o tempo de morte observado (  
d̂id hat sub i  
𝑑̂𝑖), o decodificador aplica a regra de decisão da vizinhança mais próxima contra os parâmetros ideais do protocolo (  
d0d sub 0  
𝑑0 e   
d1d sub 1  
𝑑1), usando o limiar divisor   
ηeta  
𝜂:

ẑi={0,se d̂i\<η1,se d̂i\>ηz hat sub i equals 2 cases; Case 1: 0 comma se d hat sub i is less than eta; Case 2: 1 comma se d hat sub i is greater than eta end-cases;  
𝑧̂𝑖=0,se 𝑑̂𝑖\<𝜂1,se 𝑑̂𝑖\>𝜂  
Se o ruído destruiu o anel ou impediu o nascimento do ciclo, o sistema aponta uma **falha de integridade topológica** e o bloco é marcado como corrompido.  
4\. Recomposição e Descriptografia (Qual era a mensagem?)  
Todos os bits recuperados são concatenados na ordem exata das posições físicas até remontar o fluxo binário original. Esse fluxo é convertido de volta para bytes, gerando o bloco contendo o Nonce, o Texto Cifrado e a Tag de Autenticação. Por fim, a primitiva **AEAD (como AES-GCM)** processa o bloco. Se a tag for válida, a mensagem em claro é revelada.  
---

💻 Implementação do Decodificador Reverso em Python  
O código abaixo projeta de forma rigorosa o processo reverso, integrando o extrator topológico local e o sincronizador de posições baseado em chave criptográfica.  
python  
import hashlib  
import hmac  
import math  
import numpy as np

class TopologicalGlyphDecoder:  
    """  
    Decodificador reverso rigoroso.  
    Reconstrói posições através de expansão criptográfica e extrai   
    os bits modulados medindo a evolução topológica das janelas 3x3.  
    """  
    def \_\_init\_\_(self, key: bytes, theta=0.8, valid\_chars: str \= "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"):  
        self.master\_key \= key  
        self.valid\_alphabet \= set(valid\_chars)  
        self.theta \= theta  
          
        \# Parâmetros de filtração idênticos aos do codificador (Sincronizados)  
        self.a\_i \= 0.1  
        self.d\_0 \= 0.3  
        self.d\_1 \= 0.6  
        self.eta \= (self.d\_0 \+ self.d\_1) / 2.0

    def \_derive\_pseudo\_random\_sequence(self, salt: bytes, length: int) \-\> bytes:  
        """HKDF-Expand determinístico baseado em HMAC-SHA256 (Sincronizado)"""  
        t \= b""  
        okm \= b""  
        block\_index \= 1  
        while len(okm) \< length:  
            ctx \= t \+ salt \+ bytes(\[block\_index\])  
            t \= hmac.new(self.master\_key, ctx, hashlib.sha256).digest()  
            okm \+= t  
            block\_index \+= 1  
        return okm\[:length\]

    def parse\_carrier\_text(self, text: str) \-\> list:  
        """Identifica os slots válidos no texto recebido"""  
        return \[i for i, char in enumerate(text) if char in self.valid\_alphabet\]

    def reconstruct\_positions(self, text: str, payload\_bit\_count: int, doc\_id: str) \-\> list:  
        """  
        Reconstrói exatamente a mesma sequência de posições usada na dispersão,  
        garantindo a sincronização exata do canal esteganográfico.  
        """  
        eligible\_positions \= self.parse\_carrier\_text(text)  
        total\_slots \= len(eligible\_positions)  
          
        salt \= doc\_id.encode('utf-8')  
        estimated\_bytes\_needed \= payload\_bit\_count \* 8 \* 4  
        crypto\_stream \= self.\_derive\_pseudo\_random\_sequence(salt, estimated\_bytes\_needed)  
          
        shuffled\_positions \= list(eligible\_positions)  
        byte\_ptr \= 0  
          
        \# Algoritmo Fisher-Yates reverso idêntico para garantir o mesmo estado interno  
        for i in range(total\_slots \- 1, total\_slots \- payload\_bit\_count \- 1, \-1):  
            max\_val \= i \+ 1  
            bytes\_needed \= math.ceil(max\_val.bit\_length() / 8\)  
              
            while True:  
                chunk \= crypto\_stream\[byte\_ptr : byte\_ptr \+ bytes\_needed\]  
                byte\_ptr \+= bytes\_needed  
                val \= int.from\_bytes(chunk, byteorder='big')  
                limit \= (1 \<\< (bytes\_needed \* 8)) \- ((1 \<\< (bytes\_needed \* 8)) % max\_val)  
                if val \< limit:  
                    j \= val % max\_val  
                    break  
                      
            shuffled\_positions\[i\], shuffled\_positions\[j\] \= shuffled\_positions\[j\], shuffled\_positions\[i\]  
              
        return shuffled\_positions\[total\_slots \- payload\_bit\_count:\]

    def extract\_local\_persistence\_h1(self, window: np.ndarray):  
        """Calcula de forma exata os tempos de nascimento e morte do ciclo H1"""  
        ring\_pixels \= \[  
            window\[0,0\], window\[0,1\], window\[0,2\],  
            window\[1,0\],              window\[1,2\],  
            window\[2,0\], window\[2,1\], window\[2,2\]  
        \]  
        t\_birth \= max(ring\_pixels)  
        t\_death \= window\[1,1\]  
          
        if t\_birth \>= t\_death:  
            return None \# Colapso topológico prematuro  
        return (t\_birth, t\_death)

    def decode\_window(self, window: np.ndarray) \-\> int:  
        """Decodifica a janela baseado no limiar de decisão métrico eta"""  
        diagram \= self.extract\_local\_persistence\_h1(window)  
        if diagram is None:  
            raise ValueError("Falha Crítica: Assinatura topológica corrompida na janela.")  
              
        \_, observed\_death \= diagram  
        return 0 if observed\_death \< self.eta else 1

    def recover\_message\_stream(self, text: str, document\_pixels: dict, payload\_bit\_count: int, doc\_id: str) \-\> list:  
        """  
        Orquestra a extração reversa completa de todas as janelas   
        e reconstrói o fluxo de bits original.  
        """  
        \# 1\. Recupera a ordem das posições usando a chave criptográfica  
        target\_positions \= self.reconstruct\_positions(text, payload\_bit\_count, doc\_id)  
          
        \# Ordena as posições físicas para garantir que o fluxo de leitura case com a dispersão  
        \# A dispersão associou zip(selected\_positions, bit\_stream)  
        \# Para ler de volta no sentido correto da stream, associamos na mesma ordem gerada  
        recovered\_bits \= \[\]  
        for pos in target\_positions:  
            window\_matrix \= document\_pixels\[pos\]  
            bit \= self.decode\_window(window\_matrix)  
            recovered\_bits.append(bit)  
              
        return recovered\_bits

\# \=====================================================================  
\# Simulação do Ataque Reverso (Extração de Dados)  
\# \=====================================================================  
if \_\_name\_\_ \== "\_\_main\_\_":  
    \# Contexto idêntico compartilhado entre as pontas (Chave e Contexto)  
    chave\_secreta \= b"K\_master\_topological\_glyph\_cipher\_2026"  
    documento\_id \= "DOC\_REDUNDANT\_AUDIT\_001"  
    texto\_recebido \= "O relatorio de analise estrutural devera ser entregue amanha pela manha no hub de biomedicina."  
    tamanho\_payload \= 12  
      
    \# Simulando os dados gerados pelo codificador (O que chegou no receptor)  
    \# Posições simuladas que foram selecionadas pelo Fisher-Yates criptográfico  
    decoder \= TopologicalGlyphDecoder(key=chave\_secreta)  
    posicoes\_alvo \= decoder.reconstruct\_positions(texto\_recebido, tamanho\_payload, documento\_id)  
      
    \# Bits originais simulados que foram embutidos  
    bits\_originais \= \[1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0\]  
      
    \# Gera o dicionário de matrizes de pixels ruidosas simulando o canal recebido  
    pixels\_documento\_recebido \= {}  
      
    \# Preenche todas as posições com janelas base padrão  
    for i in range(len(texto\_recebido)):  
        pixels\_documento\_recebido\[i\] \= np.ones((3,3)) \* 0.95  
          
    \# Modula as janelas alvo com os bits e adiciona ruído uniforme L\_infty de canal  
    for pos, bit in zip(posicoes\_alvo, bits\_originais):  
        \# Cria a estrutura topológica local  
        win \= np.ones((3, 3)) \* 0.1 \# Anel (a\_i \= 0.1)  
        win\[1,1\] \= 0.3 if bit \== 0 else 0.6 \# Centro (d\_0=0.3, d\_1=0.6)  
          
        \# Adiciona ruído de transmissão estável (\< epsilon)  
        ruido \= np.random.uniform(-0.03, 0.03, size=(3,3))  
        pixels\_documento\_recebido\[pos\] \= np.clip(win \+ ruido, 0.0, 1.0)

    print("=== EXECUTANDO PROCESSO DE RECUPERAÇÃO REVERSA \===")  
    print(f"Buscando {tamanho\_payload} blocos ocultos usando a chave mestra...")  
      
    \# Executa a extração  
    bits\_recuperados \= decoder.recover\_message\_stream(  
        text=texto\_recebido,   
        document\_pixels=pixels\_documento\_recebido,   
        payload\_bit\_count=tamanho\_payload,   
        doc\_id=documento\_id  
    )  
      
    print("\\nFluxos de Informação Comparados:")  
    print(f" \-\> Bits Enviados:    {bits\_originais}")  
    print(f" \-\> Bits Recuperados: {bits\_recuperados}")  
      
    \# Verificação estrita de igualdade matemática dos fluxos  
    assert bits\_recuperados \== bits\_originais, "Erro Crítico: O fluxo recuperado diverge do original\!"  
    print("\\n\[Veredicto\]: Processo reverso executado com sucesso absoluto. Mensagem íntegra.")

Use o código com cuidado.  
---

🛡️ O que torna essa recuperação robusta?

1. **Invariância à Ordem do Texto:** Como a ordenação de extração mapeia diretamente a sequência gerada pelo Fisher-Yates, o decodificador reconstrói a fila exata de bits sem depender de o texto estar ordenado de forma crescente na string, o que confere blindagem contra análises de ordenamento textual simples.  
2. **Imunidade a Falsos Positivos:** Caracteres que não foram modificados (glifos normais do texto portador) possuem valores de pixels altos, disparando a exceção de colapso topológico prematuro (`t_birth >= t_death`). Isso evita que ruídos em letras não utilizadas sejam interpretados erroneamente como bits válidos.

