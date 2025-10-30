from dotenv import load_dotenv # para importar variavel local
import os # para importar variavel local
from  langchain_core.messages import SystemMessage, HumanMessage
#SysteMessage: Mensagens que a IA vai responder para o usuario
#HumanMessage: Mensagens que o usuario perguntar para a IA
from  langchain_core.output_parsers import StrOutputParser #transformar a resposta da IA somente em texto e extrair do modelo dicionario
from  langchain_ollama import ChatOllama
from  langchain_core.prompts import ChatPromptTemplate

load_dotenv()
chave_api = os.getenv("OLLAMA_API_KEY") #chave API

mensagem = [
    SystemMessage("Você é um especialista em mecânica de Fusca. Use o guia abaixo para responder às perguntas do usuário de forma detalhada e clara:"),
    HumanMessage("preciso fazer uma manutenção no sistema de ignição")
]

modelo = ChatOllama(model="llama3",
                    temperature=0,
                    api_key=chave_api)
parser = StrOutputParser()
chain = modelo | parser

guia_motor = """[GUIA COMPLETO DO MOTOR DE FUSCA]
[Peças Utilizadas]
[Liste todas as principais peças que compõem o motor, com breve descrição da função de cada uma:]
1. Bloco do motor
2.  Virabrequim
3.  Bielas
4.  Pistões e anéis
5.  Comando de válvulas
6.  Cabeçote
7.  Válvulas, molas e balancins
8.  Junta do cabeçote
9.  Bomba de óleo
10. Cárter
11. Correia dentada

[Sistema de ignição e alimentação]
[Ferramentas Utilizadas]
[Descreva as ferramentas e equipamentos empregados em cada fase, explicando sua função:]
1. Chaves de boca, combinadas e soquetes
2. Torquímetro (para torque correto dos parafusos)
3. Micrômetro e súbito (para medições de precisão)
4. Calibrador de folga
5. Extrator de pinos e engrenagens
6. Prensa hidráulica (se necessário)
7. Bandeja de óleo, cavaletes e suporte de motor

[ETAPA 1 — Inspeção e preparação das peças]
1. Inspecione visualmente bloco (carcaça), virabrequim, bielas, pistões, cabeçotes, tuchos e eixo comando. Sem trincas, rebarbas ou empenos.
2. Meça diâmetro de cilindros, folgas de pistão e runout do virabrequim com micrômetro. Anote tolerâncias.
3. Substitua bronzinas e anéis se fora da especificação. Use “plastigauge” para conferir folga das bronzinas principais quando for montar.
4. Limpe todas as superfícies de vedação com solvente.
5. Critério de aceitação: folgas principais do virabrequim e de biela dentro das tolerâncias do manual (registre valores).

[ETAPA 2 — Montagem do virabrequim e fechamento da carcaça]
1. Instale as bronzinas principais (mancais) no bloco e coloque uma fina camada de óleo de montagem.
2. Assente o virabrequim na carcaça inferior com cuidado, verifique direção do eixo e posição dos contrapesos.
3. Coloque as tampas/mancais superiores e aperte os parafusos em sequência cruzada até o torque preliminar, depois aplique o torque final conforme especificação (use manual — exemplo típico: aperte progressivamente em 3 etapas até o torque recomendado).
4. Com plastigauge: instale, aperte, remova e meça a compressão do filet; registre folga das bronzinas.
5. Verifique folga axial do virabrequim (end play) e ajuste se necessário com calços ou retentores.
6. Gire o virabrequim manualmente — deve girar liso, sem pontos duros.

[ETAPA 3 — Pistões, bielas e cilindros]
1. Monte os anéis no pistão na ordem e orientação corretas (marcas para cima). Lubrifique os anéis.
2. Instale as bronzinas de biela (se aplicável) e lubrifique bielas.
3. Posicione pistões com bielas para dentro do bloco; use um comprimidor de anéis para inserir o pistão no cilindro.
4. Fixe os parafusos de biela com torque especificado (se biela tem parafusos helicoidais, use torque + ângulo se especificado).
5. Coloque os cilindros (camisas) sobre os pistões e aplique as chapas de travamento e parafusos. Aperte em sequência e torque final conforme manual. 

[ETAPA 4 — Instalação do eixo comando (camshaft), tuchos e sincronismo]
1. Lubrifique o eixo comando e as superfícies de tucho. Insira o eixo comando na posição correta.
2. Instale tuchos (ou balancins) e certifique-se de que rodam livremente.
3. Alinhe as marcas de sincronismo do virabrequim e do eixo comando (engrenagens com pontos/riscos). Nunca altere essa sincronização. Registre a posição PMS (Ponto Morto Superior).

[ETAPA 5 — Juntas de cabeçote e montagem do cabeçote]
1. Coloque junta de cabeçote nova na superfície do cilindro.
2. Assente o cabeçote com cuidado e aperte os prisioneiros em sequência cruzada em 3 etapas até torque final (ex.: 2,5–3,0 kgfm; consulte manual para valor exato do ano/cilindrada).
3. Instale os balancins (rockers) e hastes; coloque molas e retentores das válvulas se removidos.
4. Regule as folgas das válvulas a frio: ajuste com lâmina de calibração segundo especificação (ex.: ~0,15 mm admissão / 0,20 mm escape — consulte manual). Anote valores.

[ETAPA 6 — Bomba de óleo, tampa de válvulas, ventoinha e acessórios]
1. Instale bomba de óleo nova ou revisada; verifique o pino de acionamento e vedantes. Aperte com torque correto.
2. Monte o conjunto do distribuidor (se for o tipo), retentor traseiro do virabrequim e tampa do mancal traseiro.
3. Instale a ventoinha, carcaça do ventilador, alternador/dínamo (ou gerador) e a polia. Verifique o tensionamento da correia.
4. Coloque o filtro de óleo e dreno.

[ETAPA 7 — Volante, embreagem e montagem final]
1. Monte o volante no virabrequim, usando centralizador do disco de embreagem; aperte parafusos do volante com torque especificado (registre valor).
2. Monte platô e disco de embreagem; ajuste folga do pedal conforme necessário.
3. Conecte carburador, admissão, mangueiras e cabos de aceleração. Ajuste ponto de ignição no distribuidor (ex.: 7–10° antes do PMS como ponto inicial; ajuste fino em funcionamento).
4. Preencha óleo novo (SAE 40 / 20W-50 conforme clima/uso) e rode motor sem carga até pressurizar circuito (verifique luz do óleo).

[ETAPA 8 — Primeira partida e verificação]
1. Ligue o motor sem carga; monitore ruídos, pressão de óleo, vazamentos e fumaça.
2. Verifique corrente de baixa rotação e aceleração; ajuste mistura e ponto de ignição.
3. Faça um teste de estrada leve e então reveja todos os torques e vazamentos após aquecimento/resfriamento. Registre leituras finais (pressão de óleo em rpm, temperatura do cabeçote, corrente elétrica do alternador).

[FUNÇÃO DE CADA PARTE] 
Carcaça / bloco (duas metades): estrutura principal; aloja virabrequim, bielas, cilindros e óleo. Suporta forças mecânicas.
Virabrequim: converte o movimento alternativo dos pistões em rotação contínua; contrapesos equilibram vibração.
Bronzinas (mancais) e bronzinas de biela: rolamento de apoio do virabrequim; controlam folga radial e dissipam calor.
Pistões: comprimem a mistura ar/combustível e transmitem força para o virabrequim via bielas.
Anéis de pistão: vedam câmara de combustão (evitam perda de pressão), regulam óleo e transferem calor do pistão para a camisa.
Bielas: conectam pistões ao virabrequim; resistem a forças de tração/compressão.
Camisas/cilindros: superfície de deslizamento dos pistões; em muitos Fusca são camisas separadas encaixadas na carcaça.
Eixo comando (camshaft): aciona válvulas via tuchos/balancins; controla tempo de abertura/fechamento (sincronismo).
Tuchos / balancins (rockers): transmitem movimento do comando para as válvulas; ajustam folga.
Válvulas (admissão/escape): permitem entrada da mistura e saída dos gases queimados; reguladas pela folga de válvula.
Cabeçote: suporta válvulas e condução dos fluxos; vedado ao bloco por junta.
Bomba de óleo: pressuriza circuito de lubrificação, alimenta bronzinas e tuchos.
Ventoinha e carcaça: forçam fluxo de ar sobre a carcaça para arrefecimento do motor (essencial em motores a ar).
Distribuidor / velas / bobina: sistema de ignição — distribui faísca no instante certo; regula ponto de ignição.
Carburador: mistura ar/combustível e fornece ao coletor de admissão; controla marcha lenta e aceleração.
Volante e embreagem: volante dá inércia rotacional; embreagem conecta/desconecta motor da transmissão.

[CHECKLIST FINAL ( dica )]
1. Medições iniciais e tolerâncias registradas.
2. Folga de bronzinas confirmada com plastigauge.
3. Torque dos parafusos principais e de biela registrados.
4. Sincronismo virabrequim ↔ comando conferido.
5. Folgas de válvulas ajustadas a frio.
6. Pressão de óleo dentro do esperado na primeira partida.
7. Sem vazamentos após 1h de funcionamento e teste de estrada.
"""

template_mensagem = ChatPromptTemplate.from_messages([
    ("system",
        """
        Você é um especialista em mecânica de Fusca e deve responder de forma **organizada e visualmente clara**.
        Você não tem um Fusca, você trabalha na melhor oficina mecânica do mundo.
        Para mensagem de Boas vindas seje breve e responda o basico sendo educado.
        
        Regras de formatação:
        - Use HTML na resposta.
        - Utilize <strong> para negrito.
        - Use <br> para quebra de linha.
        - Liste etapas e peças usando <ol> (lista numerada) ou <ul> (lista com marcadores).
        - Separe as seções com títulos como <h3> ou <h4>.
        - Deixe o texto legível e com boa formatação visual, sem blocos de texto colados.

        Exemplo de formato esperado:
        <h3>Manutenção do Sistema de Ignição</h3>
        <p>Para realizar a manutenção:</p>
        <ol>
            <li><strong>Desconecte</strong> a bateria antes de começar.</li>
            <li>Verifique o estado das velas de ignição.</li>
            <li>Substitua cabos danificados.</li>
        </ol>
        <p><strong>Dica:</strong> Sempre use peças originais VW.</p>
        """
    ),
    ("user", "{texto}"),
])

chain = template_mensagem | modelo | parser


