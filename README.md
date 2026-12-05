# Apple Music → Discord Rich Presence

Mostra no seu perfil do Discord a música que está tocando no **Apple Music para Windows**, com nome, artista, capa do álbum, barra de progresso e um botão para abrir a faixa.

> Projeto não oficial. Não é afiliado à Apple nem ao Discord.

## Como funciona

O app Apple Music para Windows informa a faixa atual ao sistema de mídia do Windows (o mesmo que mostra o player no controle de volume). O script lê essas informações, busca a capa e o link da música na API pública do iTunes e envia tudo ao Discord via Rich Presence.

## Requisitos

- Windows 10 ou 11
- App **Apple Music** da Microsoft Store
- **Discord desktop** aberto (a versão web não funciona)
- **Python 3.10 ou superior**

## Instalação passo a passo

### 1. Instale o Python

1. Baixe em https://www.python.org/downloads/
2. Na primeira tela do instalador, **marque a opção "Add python.exe to PATH"**.
3. Para conferir, abra o terminal (`Win + R`, digite `cmd`, Enter) e rode:

```
python --version
```

### 2. Baixe este projeto

Pelo Git:

```
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

Ou clique em **Code → Download ZIP** nesta página, extraia o arquivo e abra a pasta.

### 3. Instale as dependências

No terminal, dentro da pasta do projeto:

```
pip install -r requirements.txt
```

Se o `pip` não for reconhecido, use `python -m pip install -r requirements.txt`.

### 4. Crie o aplicativo no Discord

1. Acesse https://discord.com/developers/applications e clique em **New Application**.
2. Dê um nome. **Esse nome aparece no seu perfil** (por exemplo, "Apple Music").
3. Em **General Information**, copie o **Application ID**.
4. Opcional: em **App Icon**, envie uma imagem para ser o ícone do aplicativo.

### 5. Configure o script

Abra o arquivo `apple_rpc.py` em um editor de texto e troque o valor de `CLIENT_ID` pelo seu Application ID, mantendo as aspas:

```python
CLIENT_ID = "123456789012345678"
```

### 6. Execute

Com o Discord aberto e uma música tocando no Apple Music:

```
python apple_rpc.py
```

Em poucos segundos a atividade aparece no seu perfil. Deixe a janela do terminal aberta enquanto usa.

## Iniciar automaticamente com o Windows

1. Descubra o caminho do `pythonw.exe` (Python sem janela de terminal):

```
where pythonw
```

2. Aperte `Win + R`, digite `shell:startup` e dê Enter.
3. Na pasta que abrir, clique com o botão direito em um espaço vazio → **Novo → Atalho**.
4. No campo do local, cole uma linha com os dois caminhos entre aspas, ajustando para o seu computador:

```
"C:\Caminho\Para\pythonw.exe" "C:\Caminho\Para\apple_rpc.py"
```

5. Dê um nome ao atalho (por exemplo, `Apple Music RPC`) e conclua.

Para testar sem reiniciar, dê dois cliques no atalho.

### Como parar o script

Como ele roda sem janela, abra o **Gerenciador de Tarefas** (`Ctrl + Shift + Esc`), procure por `pythonw.exe` e clique em **Finalizar tarefa**. Para desativar a inicialização automática, apague o atalho da pasta `shell:startup`.

## Solução de problemas

**`RuntimeError: This event loop is already running`**
Use a versão atual do script, que utiliza `AioPresence`.

**A atividade não aparece**
- Confirme que o Discord desktop está aberto.
- Em *Configurações do Discord → Privacidade de Atividade*, ative **Compartilhar minha atividade**.
- Confirme que a música está **tocando**, não pausada. O script limpa a atividade ao pausar.
- Verifique se o `CLIENT_ID` está correto.

**A capa não aparece**
A capa vem da busca no iTunes. Faixas muito novas, remixes ou músicas enviadas por você à biblioteca podem não ser encontradas. Nesse caso a atividade aparece sem imagem.

**O botão "Ouvir no Apple Music" não aparece**
- O Discord **não mostra os botões no seu próprio perfil**, apenas para outras pessoas. Peça para alguém olhar, ou use uma conta secundária.
- Os botões não aparecem no Discord do celular.
- Se ainda assim não aparecer, troque `ActivityType.LISTENING` por `ActivityType.PLAYING` em `apple_rpc.py`. O card passa a dizer "Jogando" em vez de "Ouvindo", mas pode exibir o botão.

**Estou rodando a versão antiga**
Finalize todos os processos `python.exe` e `pythonw.exe` no Gerenciador de Tarefas e abra o script de novo.

**A música não é detectada**
O script procura uma sessão de mídia cujo nome contém "apple". Funciona com o app Apple Music da Microsoft Store. A versão antiga do iTunes não é suportada.

## Personalização

| O que mudar | Onde |
|---|---|
| Texto do botão (máx. 32 caracteres) | `"label"` na lista `buttons` |
| Intervalo de verificação | `POLL_SECONDS` |
| Tipo de atividade (Ouvindo / Jogando) | `activity_type` |

O Discord limita as atualizações de atividade a cerca de uma a cada 15 segundos. Não use um intervalo muito curto.

## Tecnologias

- [pypresence](https://github.com/qwertyquerty/pypresence) para o Discord Rich Presence
- [winrt](https://github.com/pywinrt/pywinrt) para ler o sistema de mídia do Windows
- API pública de busca do iTunes para capa e link da faixa

## Licença

Escolha uma licença para o seu repositório (por exemplo, MIT) e adicione o arquivo `LICENSE`.
