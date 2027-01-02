# Elica Connect Plus

Integração do Home Assistant para os exaustores **Elica Connect** da [Elica](https://www.elica.com), ou seja, os que se controlam com a aplicação Elica Connect. Funciona através da nuvem da Elica, com a qual comunica por meio de uma biblioteca própria.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md)

> Testada com: **Elica Illusion** (modelo 7, código de produto PRF0172645B). A página [Compatibilidade](docs/guides/compatibility.pt.md) indica o que foi verificado com esta versão e o que ainda não foi.

<!-- index:start -->
**Índice**

1. [Versões do Home Assistant](#versões-do-home-assistant)
2. [O que pode fazer](#o-que-pode-fazer)
3. [Entidades](#entidades)
4. [Como chegam os dados](#como-chegam-os-dados)
5. [Exaustores](#exaustores)
6. [Instalação](#instalação)
7. [Remoção](#remoção)
8. [Atualizar a partir da versão 1.0](#atualizar-a-partir-da-versão-10)
9. [Opções](#opções)
10. [Limitações](#limitações)
11. [Se algo não funcionar](#se-algo-não-funcionar)
12. [Guias](#guias)
13. [Desenvolvimento](#desenvolvimento)
14. [Licença](#licença)
15. [Agradecimentos](#agradecimentos)
16. [Aviso legal](#aviso-legal)
<!-- index:end -->

## Versões do Home Assistant

| Versão | Home Assistant |
|---|---|
| Mínima | **2026.7.0** |
| Testada até à | **2026.12** |

Cada versão da integração é testada com todas as versões mensais do Home Assistant compreendidas entre estas duas.

## O que pode fazer

- Ligar o exaustor quando a placa de cozinha está em funcionamento e aumentar a velocidade quando a qualidade do ar piora
- Desligá-lo automaticamente alguns minutos depois de cozinhar
- Receber uma notificação quando for necessário lavar o filtro de gorduras
- Utilizar as luzes do exaustor como luzes de presença à noite

## Entidades

- **Ventilador**, com o nome do exaustor — velocidades predefinidas (baixa, média, alta, intensiva e boost) e modo automático
- **Luz** — brilho, branco regulável e cinco tons predefinidos
- **Luz ambiente** — segunda luz, nos exaustores que a têm
- **Brilho da luz** — percentagem enquanto a luz está acesa; com a luz apagada, o valor é desconhecido
- **Tom da luz** — enquanto a luz está acesa, nome e temperatura em kelvin, por exemplo *Quente (3650 K)*; apenas com branco regulável
- **Temporizador** — minutos que faltam para o exaustor se desligar
- **Fim do temporizador** — hora a que o temporizador desliga o motor
- **Filtro** — eficiência do filtro de gorduras, em percentagem
- **Qualidade do ar** — de excelente a muito má, enquanto o exaustor a mede
- **Temporizador da velocidade** — minutos que faltam para o exaustor passar de uma velocidade intensiva para uma mais baixa
- **Velocidade** — nome da velocidade; é opcional e destina-se a painéis e anúncios de voz
- **Ligação** — indica se o exaustor está ligado à nuvem; após 5 minutos sem contacto, o sensor passa a indicar *Desligado* e as outras entidades, exceto o filtro, ficam indisponíveis
- **Filtro de carvão, código de avaria** — entidades de diagnóstico, desativadas por predefinição
- **Atualização do Elica Connect Plus** — avisa quando há uma versão nova, se copiou os ficheiros manualmente; com o Marketplace ou o HACS não existe

O estado é atualizado em tempo real. Quando envia um comando, a alteração aparece de imediato; se a nuvem o recusar, o estado anterior é reposto e uma mensagem explica o motivo.

## Como chegam os dados

As alterações chegam da nuvem da Elica normalmente em cerca de 20 segundos, por vezes mais tarde. Além disso, é feita uma leitura completa a cada 5 minutos, ou a cada 30 segundos enquanto as atualizações em tempo real estiverem interrompidas.

## Exaustores

As novas instalações reconhecem automaticamente as funções dos modelos 1 a 9. Só o modelo 7 foi verificado num exaustor real; os restantes seguem a descrição do fabricante. Em qualquer outro exaustor funcionam o ventilador, a luz e o filtro; as outras funções ativam-se com os códigos que pode encontrar com a ajuda do guia [DISCOVERY.pt.md](custom_components/elica_connect_plus/DISCOVERY.pt.md).

Não são compatíveis os exaustores que não funcionam com a aplicação Elica Connect nem o purificador de ar Snap, que utiliza outros códigos.

## Instalação

Antes de começar, instale a aplicação Elica Connect, crie uma conta e adicione o exaustor. Continue apenas quando o exaustor já funcionar na aplicação.

O Home Assistant pode detetar automaticamente o exaustor na rede doméstica e apresentá-lo em *Configuração → Dispositivos & serviços*. Nesse caso, só precisa de introduzir os dados da conta. Isto funciona com o primeiro exaustor, desde que o respetivo nome de rede comece por `elccore`, como acontece com o Illusion.

1. A partir do Home Assistant 2026.11: abra *Configuração → Marketplace → Adicionar a partir do link* e introduza `https://github.com/robertomarturano/ha-elica-connect-plus`. Antes da versão 2026.11: abra HACS → ⋮ → *Repositórios personalizados* e adicione o mesmo endereço como **Integração**
2. Instale **Elica Connect Plus**, reinicie o Home Assistant e recarregue a página
3. *Configuração → Dispositivos & serviços → Adicionar integração*: escolha **Elica Connect Plus**
4. **Endereço de email**: o que utiliza na aplicação Elica Connect
5. **Palavra-passe**: a da mesma conta
6. **Exaustor**: só é pedido se a conta tiver mais do que um; adicione os restantes um de cada vez

[![Adicionar a integração](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Sem o Marketplace nem o HACS, copie `custom_components/elica_connect_plus` para a pasta `custom_components` e reinicie o Home Assistant.

**Porquê uma conta GitHub:** esta integração é adicionada a partir do seu endereço, por isso o Home Assistant pergunta ao GitHub se há uma versão nova. Liga a sua conta gratuita uma única vez, e o Home Assistant só lê informações públicas. Se a desligar, a integração continua a funcionar, mas deixa de receber os avisos de atualização. Se copiar os ficheiros manualmente, não é necessária uma conta: a própria integração procura uma versão nova uma vez por dia e sempre que verificar se há atualizações, e pode desativar esta verificação nas [opções](#opções).

## Remoção

Elimine a integração em *Configuração → Dispositivos & serviços*. Em seguida, remova-a também do Marketplace ou do HACS (ou elimine a pasta, se a copiou manualmente) e reinicie o Home Assistant. Não é necessário fazer mais nada na aplicação nem no exaustor.

## Atualizar a partir da versão 1.0

**A versão 1.0.0 será removida quando a 2.0.0 for publicada.** Deixará de ser possível transferi-la. Onde já estiver instalada, continua a funcionar, mas não receberá correções: atualize assim que a 2.0.0 for publicada.

As entidades e os respetivos ID mantêm-se, mas o ventilador passa a ter o nome do exaustor. Nas instalações existentes, o reconhecimento das funções pelo modelo está desativado; pode ativá-lo nas opções. As alterações às percentagens do ventilador são explicadas nas [notas da versão](docs/releases/2.0.0-beta.13.md) (em inglês).

## Opções

As opções encontram-se em *Configuração → Dispositivos & serviços → Elica Connect Plus → Configurar*, distribuídas por seis páginas. Cada página guarda apenas as suas próprias opções.

### Funções do exaustor

| Opção | Para que serve |
|---|---|
| Reconhecer as funções pelo modelo | Utiliza as velocidades e as funções próprias do modelo. Podem surgir novas entidades e, nos exaustores de quatro velocidades, as percentagens mudam. Só o modelo 7 (Illusion) foi verificado. |
| Adicionar um sensor com o nome da velocidade | Útil para painéis e anúncios de voz. |

### Códigos das funções

| Opção | Para que serve |
|---|---|
| Código da qualidade do ar | Illusion: 112. |
| Valor do código 64 no modo automático | Acrescenta o modo automático ao ventilador. Illusion: 16. |
| Código da cor da luz | Permite regular o branco da luz principal, de quente a frio. Illusion: 97. |
| Código da luz ambiente | Acrescenta uma segunda luz. Illusion: 100. |
| Código da cor da luz ambiente | Apenas se for possível regular o tom de branco da luz ambiente; no Illusion não é possível. |
| Código do temporizador de desligamento | Illusion: 432. |
| Código do temporizador da velocidade | Minutos que faltam para o exaustor passar automaticamente de uma velocidade intensiva para uma mais baixa. Illusion: 69. |

### Ligação

| Opção | Para que serve |
|---|---|
| Servidor das atualizações em tempo real | Altere-o apenas se a Elica mudar de servidor. |
| Porta das atualizações em tempo real | Normalmente é a 8883; a ligação é sempre encriptada. |

### Idioma

| Opção | Para que serve |
|---|---|
| Idioma da integração | Idioma dos nomes, dos estados e das mensagens. |

### Novas versões da integração

| Opção | Para que serve |
|---|---|
| Verificar atualizações automaticamente | Para quem copiou os ficheiros manualmente: uma vez por dia, e sempre que verificar se há atualizações, o Home Assistant pergunta ao GitHub se há uma versão nova e mostra-a em Configuração → Sistema → Atualizações. Nada é transferido nem instalado. Com o Marketplace ou o HACS, que já avisam, não faz nada. |

### Suporte e discovery

Com *Comunicar um problema*, descreve o que aconteceu, lê e descarrega um ficheiro com os dados técnicos e abre no GitHub o relatório já preenchido. A integração não envia nada: é o utilizador que anexa o ficheiro e envia o relatório com a sua conta do GitHub.

| Opção | Para que serve |
|---|---|
| Pesquisa de códigos: anotar as alterações no registo | Cada alteração é anotada com o prefixo 🔍 DISCOVERY. Desative a opção quando terminar, porque o registo cresce rapidamente. |

## Limitações

O exaustor não permite controlo local: sem internet ou sem a nuvem da Elica, não é possível consultar o seu estado nem enviar-lhe comandos. Também não é possível repor os indicadores dos filtros, utilizar os programas predefinidos da aplicação nem consultar as estatísticas. A integração e a aplicação Elica Connect partilham o mesmo utilizador da nuvem, pelo que uma poderia interromper por instantes as atualizações em tempo real da outra, embora tal não tenha sido observado.

## Se algo não funcionar

- **As entidades estão indisponíveis.** Há 5 minutos que a nuvem da Elica não responde ou está sem contacto com o exaustor: consulte o sensor de ligação. Verifique se a aplicação funciona e aguarde; a integração volta a tentar automaticamente.
- **O Home Assistant pede para iniciar sessão novamente.** A palavra-passe mudou. Introduza a nova quando lhe for pedida ou utilize *Reconfigurar*.
- **O sensor de ligação indica *Desligado*.** O exaustor não está ligado à nuvem. Verifique a ligação Wi-Fi do exaustor; se não for restabelecida, desligue o exaustor da corrente durante um minuto.
- **Depois de um comando, o exaustor volta ao estado anterior.** A nuvem recusou o comando ou o exaustor não o executou. Em caso de recusa, uma mensagem de erro explica o motivo. Nos outros casos, o Home Assistant apresenta o valor escolhido até o exaustor comunicar o seu estado, durante três minutos e meio no máximo: se o comando se perdeu, ou o exaustor não conseguiu comunicá-lo, volta o estado anterior e uma notificação do Home Assistant avisa; esta desaparece se a confirmação chegar mais tarde. Se o exaustor estiver a restabelecer a ligação à nuvem, o comando espera por ele durante 30 segundos no máximo e, se a nuvem o recusar por não conseguir contactar o exaustor, é enviado de novo uma única vez quando o exaustor voltar. Um comando aceite pela nuvem nunca é repetido.
- **A qualidade do ar aparece como *Desconhecido*.** O exaustor só comunica este valor enquanto o mede, normalmente no modo automático.
- **O problema continua.** Comunique-o em *Configuração → Dispositivos & serviços → Elica Connect Plus → Configurar → Suporte e discovery → Comunicar um problema*.

## Guias

- [Todos os documentos](docs/README.pt.md)
- [Automações](docs/guides/automations.pt.md)
- [Painel](docs/guides/dashboard.pt.md)
- [Alexa](docs/guides/alexa.pt.md)
- [Temporizador](docs/guides/timer.pt.md)
- [Compatibilidade](docs/guides/compatibility.pt.md)
- [Erros conhecidos](docs/releases/known-bugs.md) (em inglês)

## Desenvolvimento

Envie os pull requests para o ramo `beta`: consulte [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês). O GitHub executa as verificações do HACS, do Hassfest e do Ruff; o responsável pelo projeto executa os testes completos antes de cada publicação.

## Licença

Utilização gratuita para fins não comerciais, também para a modificar e partilhar, segundo a [PolyForm Noncommercial License 1.0.0](LICENSE). A utilização comercial requer a autorização escrita do autor, Roberto Marturano.

## Agradecimentos

Aos autores do [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (licença EPL 2.0 ou BSD de 3 cláusulas), a biblioteca com que esta integração recebe as atualizações em tempo real. É um projeto separado: os problemas desta integração comunicam-se aqui, não lá.

## Aviso legal

**O Elica Connect Plus é um projeto pessoal e não oficial. Não está afiliado à Elica S.p.A., nem é autorizado ou aprovado por ela** ou pelo Home Assistant. Os nomes e logótipos citados pertencem aos respetivos proprietários. A integração usa uma interface que a Elica não documenta publicamente: pode mudar ou deixar de funcionar a qualquer momento.

O software é fornecido «tal como está», sem garantias. Na máxima medida permitida por lei, o autor e os contribuidores não respondem pelos danos resultantes da sua utilização.

O texto completo está em [DISCLAIMER.md](DISCLAIMER.md), em sete línguas.
