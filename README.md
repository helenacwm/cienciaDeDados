[readme_md.md](https://github.com/user-attachments/files/32286462/readme_md.md)
# Algoritmo da Amizade (Python)

Este projeto é uma implementação em Python do famoso **Algoritmo da Amizade** (*The Friendship Algorithm*), inspirado na série *The Big Bang Theory* (criado originalmente pelo personagem Sheldon Cooper). 

O programa simula um fluxo de decisão interativo via terminal para tentar fazer um novo amigo por meio de uma ligação telefônica, oferecendo convites e buscando interesses em comum.

---

## 📌 Funcionalidades

- **Fluxo de Ligação:** Insiste na chamada e valida as entradas do usuário até que a pessoa atenda.
- **Convite para Comer:** A primeira opção para iniciar uma interação social.
- **Oferecer Bebida:** Caso o convite para comer seja recusado, o sistema oferece opções como chá, café ou chocolate quente.
- **Busca de Interesses:** Se as bebidas forem recusadas, o algoritmo percorre uma lista de hobbies (videogames, filmes, corrida) para encontrar pontos em comum.
- **Validação de Dados:** Trata entradas inválidas para impedir falhas durante a execução.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** [Python 3](https://www.python.org/)

---

## 🚀 Como Executar o Projeto

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone este repositório ou baixe o código fonte:
   ```bash
   git clone https://github.com/seu-usuario/seu-repositorio.git
   ```
3. Navegue até o diretório do projeto:
   ```bash
   cd seu-repositorio
   ```
4. Execute o script principal:
   ```bash
   python algoritmo_amizade.py
   ```

---

## 💻 Exemplo de Execução

```text
A pessoa atendeu a ligação? 1 (sim) ou 2 (não): 1
Ótimo! Convide a pessoa para comer.
A pessoa aceitou o convite? 1 (sim) ou 2 (não): 2
Ofereça uma bebida!
A pessoa aceitou a bebida? 1 (sim) ou 2 (não): 1
Pergunte à pessoa o que ela gosta de beber:
1 - chá
2 - café
3 - chocolate-quente
O que ela escolheu? 2
Perfeito, chame sua nova amizade para um café!
```
