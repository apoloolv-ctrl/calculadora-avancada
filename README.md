\# Calculadora Avançada



Projeto integrador da disciplina de Versionamento

e Integração Contínua (CI/CD) - FPFTECH.



\## Objetivo



Desenvolver uma calculadora em Python aplicando

versionamento de código, Conventional Commits,

testes automatizados e integração contínua.



\## Funcionalidades



\- Soma

\- Subtração

\- Multiplicação

\- Divisão

\- Potência

\- Porcentagem

\- Raiz quadrada

\- Média aritmética

\- Tratamento de erros



\## Tecnologias utilizadas



\- Python

\- Git

\- GitHub

\- GitHub Actions

\- Unittest

\- Flake8



\## Estrutura do projeto



\- src/: código-fonte da calculadora.

\- tests/: testes automatizados.

\- .github/workflows/: configuração da pipeline.

\- .gitignore: arquivos ignorados pelo Git.

\- README.md: documentação do projeto.



\## Como executar os testes



```bash

python -m unittest discover -s tests -v

```



\## Verificação de qualidade



```bash

python -m pip install flake8

python -m flake8 src tests --max-line-length=100

```



\## Pipeline CI/CD



| Estágio | Responsabilidade | Execução |

|---|---|---|

| Build | Compilar o código | Automática |

| Test | Flake8 e Unittest | Automática |

| Package | Gerar artefato ZIP | Tags |

| Deploy Staging | Simular entrega em staging | Branch main |

| Deploy Production | Simular entrega em produção | Manual por tag |



\## Versionamento



\- v1.0.0: primeira versão estável do projeto.



\## Ambientes



\- Staging: deploy automático.

\- Production: deploy manual.



Os ambientes de deploy são simulações acadêmicas.



\## Autor



Apolo Icaro



