# Aula 1 — Investigação de Defeitos no ParkFlow

**Formato:** duplas · **Duração:** 40 minutos · **Código a desenvolver:** nenhum

## A missão

Uma equipe recebeu o ParkFlow para avaliação técnica. A aplicação está funcionando, mas há suspeitas de
comportamentos que não correspondem às regras de negócio.

Sua missão é **investigar o sistema, identificar possíveis falhas e apresentar evidências** que sustentem suas conclusões.

Você pode analisar o código, consultar os requisitos, executar operações no Swagger e utilizar ferramentas de IA para
apoiar a investigação.

> Não é necessário desenvolver código, escrever testes automatizados ou corrigir a aplicação.

## O que você pode fazer

- Explorar livremente o **código-fonte** (`backend/app/`).
- Consultar o contrato em **`docs/REQUISITOS.md`**.
- Usar o **Swagger** (<http://localhost:8000/docs>).
- Executar **requisições HTTP** (Swagger, `curl` ou outra ferramenta).
- Analisar **respostas JSON** (código HTTP, corpo, códigos de erro).
- Pedir à **IA** que explique trechos de código e sugira hipóteses.
- **Comparar** a implementação com o contrato.

## Antes de começar

A instalação e a inicialização da API (veja o [`README.md`](../README.md)) devem estar prontas **antes** da contagem
de tempo. Confirme que <http://localhost:8000/docs> abre e que você consegue fazer login.

## Dinâmica (40 minutos)

| Etapa                      | Tempo  | Atividade                                                                  |
|----------------------------|-------:|----------------------------------------------------------------------------|
| 1. Apresentação da missão  | 5 min  | Compreender o desafio e os recursos disponíveis.                           |
| 2. Exploração livre        | 15 min | Investigar código, requisitos, Swagger e estrutura da aplicação.           |
| 3. Reprodução das suspeitas| 15 min | Executar cenários, analisar respostas e reunir evidências.                 |
| 4. Relatório e discussão   | 5 min  | Registrar as descobertas e apresentar conclusões.                          |

## Como registrar a investigação

Para **cada suspeita** investigada, preencha uma ficha do modelo
[`RELATORIO_INVESTIGACAO.md`](RELATORIO_INVESTIGACAO.md), com:

1. identificação da dupla;
2. requisito investigado;
3. arquivo, função ou endpoint analisado;
4. descrição da suspeita;
5. entrada ou operação usada para reproduzir;
6. resultado esperado conforme o contrato;
7. resultado efetivamente observado;
8. evidência (trecho de código, resposta JSON ou captura do Swagger);
9. conclusão: **falha confirmada** ou **hipótese não comprovada**.

## Como será avaliado

Importa a **qualidade da investigação e das evidências**, não apenas a quantidade de defeitos encontrados.
Uma hipótese bem investigada e **não comprovada** é um resultado válido e valioso — desde que você mostre como chegou a ela.

## Sobre o uso da IA

- Dê à IA **contexto**: cole a regra de `docs/REQUISITOS.md` e o trecho de código relevante.
- Trate as respostas da IA como **hipóteses**, não como fatos: confirme cada uma no contrato e na execução real.
- Uma explicação plausível do código **não prova** que o sistema se comporta como o contrato exige — **execute e observe**.

### Checklist de saída
- [ ] Pelo menos uma ficha de investigação preenchida, com evidência anexada
- [ ] Cada conclusão separa claramente o que foi **confirmado** do que é apenas **hipótese**
- [ ] Resultado esperado de cada ficha extraído de `docs/REQUISITOS.md`, não da IA
