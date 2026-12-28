# Verificação do Módulo 00

[Guia de compilação](COMO_COMPILAR_E_EXECUTAR.md) · [Bancada](BANCADA.md) · [Ficha para o aluno](CONFERENCIA.md)

## O que foi testado

| Ensaio | Resultado de referência |
|---|---|
| Compilação cruzada na raiz do módulo | 18 alvos para Pico W em Release. Para cada um, o ELF e o UF2 foram gerados em `build`. |
| Testes de lógica com CTest | 18 testes aprovados no computador. GPIOs e tempo são simulados. |
| Projetos individuais | 18 projetos exportados e compilados fora da árvore do curso. Os UF2 coincidiram com os da compilação central no ambiente de referência. |
| Extensão Pico | O importador oficial preparou cada cópia. A tarefa gerada de compilação foi executada em Linux. A interação com a interface do Windows e a transferência USB são etapas independentes. |
| Placa e instrumento | LED do P01 observado e fotografias das sete variantes com pontos de prova. Consulte os [resultados e limites](BANCADA.md). |

## Verificação automatizada desta contribuição

O fluxo [`verificacao.yml`](../.github/workflows/verificacao.yml) executa a partir de
pull requests e alterações na branch principal:

- os 18 testes de lógica em C com CMake, Ninja e CTest;
- o ensaio nativo da Unidade 01;
- a compilação cruzada dos 18 firmwares com o Pico SDK 2.1.1;
- a estrutura dos 18 arquivos UF2 gerados.

Em Linux, o ensaio completo pode ser repetido localmente por
`bash BitDogLab_00/Testes/verificar.sh` e pela execução do
`01_00/Testes/ensaio.c`, conforme as instruções desta edição.

Na revisão de 2026-12-28, a contribuição passou na validação dos 18 testes
C nativos, no ensaio nativo da Unidade 01 e na compilação cruzada dos 18
firmwares com o Pico SDK 2.1.1. Os arquivos UF2 gerados passaram pela
validação estrutural de 512 bytes.

O ambiente de verificação utilizou CMake 3.31.6, Ninja, GCC Arm 14.2.1, SDK Pico 2.1.1, picotool 2.1.1 e um compilador C nativo para as simulações. A máquina Windows da bancada também usou CMake 3.31.5. Os resultados do Windows são atribuídos apenas às práticas com registro do operador. No P09_GP18 foram confirmados os dois métodos.

Os arquivos compilados são gerados localmente e ficam fora do Git. Uma nova data de compilação, mudança no SDK ou no compilador pode alterar os arquivos produzidos. A comparação byte a byte indicada na tabela foi feita no mesmo ambiente.

## Como reproduzir os ensaios

No terminal do módulo, compile os programas e gere os projetos independentes.

```powershell
cmake -DALVO=TODOS -P Ferramentas/compilar.cmake
cmake -DALVO=TODOS -P Ferramentas/exportar.cmake
```

Extraia o ZIP escolhido em outra pasta. Dentro da cópia extraída, execute `cmake -P compilar.cmake`. Confira o nome do alvo. Para simular a lógica, volte à pasta do módulo e siga a seção de testes no fim desta página.

## Casos de comparação

- **P09_GP18** verifica o início em nível baixo e a mudança simultânea dos dois bits, mantendo intacto um terceiro pino simulado.
- **P10_GP18_GP19** exercita oito inversões do verde e vinte do azul em 2 s. Como quatro prazos coincidem, o programa faz 24 escritas de inversão.
- **E03_V1_GP18_GP19** verifica oito inversões e 200 leituras de B em 2 s. Um toque entre duas leituras pode passar despercebido. O pulso simulado de 400 ms e o pulso real estimado em 140 ms são ensaios diferentes.

## Memória nesta compilação

Valores em bytes obtidos com `arm-none-eabi-size` no formato Berkeley. As colunas do objeto correspondem apenas a `exemplo.c.o`. As colunas do ELF incluem o programa completo, as dependências do SDK e a inicialização. Na última coluna cada bloco UF2 tem 512 bytes e transporta 256 bytes de carga.

| Alvo | Objeto text | Objeto data | Objeto bss | ELF text | ELF data | ELF bss | Blocos UF2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| P01 | 12 | 0 | 0 | 6284 | 0 | 1192 | 25 |
| P02 | 28 | 0 | 0 | 6644 | 0 | 1192 | 26 |
| P03 | 36 | 0 | 0 | 6652 | 0 | 1192 | 26 |
| P04 | 76 | 0 | 0 | 6692 | 0 | 1192 | 27 |
| P05 | 32 | 0 | 0 | 6644 | 0 | 1192 | 26 |
| P06 | 32 | 0 | 0 | 6644 | 0 | 1192 | 26 |
| P07 | 40 | 0 | 0 | 6676 | 0 | 1192 | 27 |
| P08 | 24 | 0 | 0 | 6660 | 0 | 1192 | 27 |
| P09 | 16 | 0 | 0 | 6620 | 0 | 1192 | 26 |
| P10 | 60 | 0 | 0 | 7452 | 0 | 1192 | 30 |
| E03_V1 | 36 | 0 | 0 | 7536 | 0 | 1192 | 30 |
| P05_GP18 | 28 | 0 | 0 | 6584 | 0 | 1192 | 26 |
| P06_GP18 | 28 | 0 | 0 | 6584 | 0 | 1192 | 26 |
| P07_GP18 | 32 | 0 | 0 | 6744 | 0 | 1192 | 27 |
| P08_GP18 | 20 | 0 | 0 | 6728 | 0 | 1192 | 27 |
| P09_GP18 | 16 | 0 | 0 | 6536 | 0 | 1192 | 26 |
| P10_GP18_GP19 | 88 | 0 | 0 | 7408 | 0 | 1192 | 29 |
| E03_V1_GP18_GP19 | 32 | 0 | 0 | 7592 | 0 | 1192 | 30 |

As colunas `data` e `bss` indicam dados estáticos inicializados e zerados. Os zeros nos objetos da aplicação são compatíveis com o uso de constantes simbólicas e estado local. O consumo da pilha, os registradores e o uso dinâmico de memória exigem outro tipo de análise. O resultado pode mudar com o SDK, o compilador ou a otimização.

Para reproduzir após compilar P10, use um terminal com as ferramentas Arm no PATH.

```powershell
$obj = Get-ChildItem .\build\CMakeFiles\P10.dir -Recurse -File |
    Where-Object { $_.Name -in @('exemplo.c.o','exemplo.c.obj') } |
    Select-Object -First 1
if ($obj) { arm-none-eabi-size $obj.FullName }
arm-none-eabi-size .\build\P10.elf
```

## O que a simulação observa

[Testes/teste.c](Testes/teste.c) simula os GPIOs e o relógio. [Testes/previsto.c](Testes/previsto.c) fornece previsões independentes dos parâmetros do programa. O mapa de referência usado no teste está em [previsto.h](Testes/previsto.h). Os dois botões são pressionados e liberados em instantes diferentes e ficam pressionados simultaneamente em parte do ensaio. P10 e E03_V1 atravessam a virada de um contador de 32 bits. O programa de teste tem estado próprio para representar os registradores simulados.

O simulador não avalia níveis elétricos, tolerância do temporizador real, repique mecânico, atraso das instruções ou montagem da placa. As previsões correspondem aos parâmetros distribuídos.

## Como repetir o teste de lógica no computador

O teste é opcional e requer um compilador C11 nativo do computador, como GCC, além de CMake e Ninja. Abra um terminal configurado para esse compilador. Mantenha o compilador Arm para os firmwares em `build` e o compilador nativo para a simulação em `build-testes`.

```powershell
cmake -S Testes -B build-testes -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build-testes
ctest --test-dir build-testes --output-on-failure
ctest --test-dir build-testes -R '^P10$' -V
```

Em Linux com Bash, CMake, Ninja e GCC também é possível executar `bash Testes/verificar.sh`. As duas rotas exercitam os mesmos casos.
