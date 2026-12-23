# Projeto Final de Fundamentos de Programação

Realizado pelos alunos do primeiro ano da Licenciatura em Tecnologias Digitais e Segurança da Informação:

- Daniel de Mesquita Palma, nº 132606
- Diogo Miguel de Perdigão Fernandes, nº 148810
- Afonso Filipe Teles Lopes, nº 148806

## PyVault: Cofre Digital em CLI

Aplicação de consola para guardar notas privadas de vários utilizadores.

## Funcionalidades
- Registo com password protegida por hash SHA-256 e salt
- Login com bloqueio de 30 segundos após 3 tentativas falhadas
- Criação de notas cifradas (Fernet)
- Consulta e decifragem das notas
- Dados guardados em `data/cofre.json`

## Como executar
Instalar a biblioteca necessária:

    py -m pip install cryptography

Correr o programa:

    py src/main.py

Em macOS ou Linux, usar `python3` em vez de `py`.

## Estrutura
- `src/main.py`: menus e lógica da aplicação
- `src/nota.py` e `src/utilizador.py`: classes do projeto
- `src/segurancaHelper.py` e `src/gestorThreads.py`: módulos fornecidos pela unidade curricular
- `data/cofre.json`: dados dos utilizadores

