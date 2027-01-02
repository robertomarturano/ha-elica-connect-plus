# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md)

Como controlar o exaustor por voz e reproduzir anúncios de voz num Echo. Nada disto faz parte da integração: configura-se no seu próprio Home Assistant.

<!-- index:start -->
**Índice**

1. [O que é necessário](#o-que-é-necessário)
2. [Expor o exaustor](#expor-o-exaustor)
   1. [Nome](#nome)
   2. [Com a skill configurada manualmente](#com-a-skill-configurada-manualmente)
3. [O que pode dizer](#o-que-pode-dizer)
4. [Velocidades predefinidas, tons e temporizador](#velocidades-predefinidas-tons-e-temporizador)
5. [Anúncios de voz](#anúncios-de-voz)
   1. [Lembrete para lavar o filtro](#lembrete-para-lavar-o-filtro)
   2. [Exaustor esquecido ligado](#exaustor-esquecido-ligado)
6. [Se algo não funcionar](#se-algo-não-funcionar)
<!-- index:end -->

## O que é necessário

| Para | Precisa de |
|---|---|
| Controlar o exaustor | a skill do Home Assistant para a Alexa: com o Home Assistant Link, a subscrição que antes se chamava Cloud, ou [configurada manualmente](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Ouvir anúncios de voz num Echo | uma integração que os reproduza. Os exemplos utilizam *Alexa Media Player*, disponível no HACS |

## Expor o exaustor

1. Aceda a *Configuração → Assistentes de voz* e ative **Alexa**
2. Em *Expor*, adicione `fan.exaustor` e as luzes
3. Na aplicação Alexa, associe a skill *Home Assistant* e diga «Alexa, procura dispositivos»

Não exponha os sensores nem o temporizador: tornam a lista mais longa e são pouco úteis por voz.

### Nome

A Alexa utiliza um só nome para cada entidade. O ventilador tem o nome do exaustor: se a Alexa o confundir com outro dispositivo, atribua-lhe outro nome em *Expor* e volte a procurar os dispositivos.

### Com a skill configurada manualmente

```yaml
alexa:
  smart_home:
    locale: pt-BR
    filter:
      include_entities:
        - fan.exaustor
        - light.exaustor_luz
        - light.exaustor_luz_ambiente
        - script.hood_boost
    entity_config:
      fan.exaustor:
        name: Exaustor
```

`locale` é o idioma do seu Echo: sem esta linha, o Home Assistant utiliza `en-US`, ou seja, o inglês dos Estados Unidos. Para o português, só aceita `pt-BR`. Se o ficheiro contiver este filtro, as escolhas feitas na interface deixam de ser tidas em conta.

## O que pode dizer

Na documentação do Home Assistant sobre a Alexa, a única variante do português indicada é a do Brasil (`pt-BR`). As frases seguintes são exemplos em português europeu: adapte-as à língua configurada no seu Echo.

| Frase | Efeito |
|---|---|
| «Alexa, liga o exaustor» | liga-o na velocidade mais baixa |
| «Alexa, desliga o exaustor» | desliga o motor; a luz fica como está |
| «Alexa, põe o exaustor a 60 por cento» | seleciona a terceira velocidade |
| «Alexa, acende a luz do exaustor» | acende-a com o último brilho utilizado ou com o máximo |
| «Alexa, põe a luz do exaustor a 30 por cento» | regula o brilho |
| «Alexa, põe a luz do exaustor em branco quente» | muda o tom, nos exaustores com branco regulável |

## Velocidades predefinidas, tons e temporizador

A Alexa não reconhece as velocidades predefinidas do ventilador, os tons da luz nem o temporizador. Crie um script para cada velocidade, tom ou duração de que precisar, exponha-o e diga, por exemplo, «Alexa, liga exaustor no máximo». O script do temporizador só funciona com o motor já ligado: consulte [Temporizador](timer.pt.md).

```yaml
script:
  hood_boost:
    alias: Exaustor no máximo
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.exaustor
        data:
          preset_mode: boost
  hood_automatic:
    alias: Exaustor automático
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.exaustor
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Exaustor com luz quente
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.exaustor_luz
        data:
          effect: very_warm
  hood_cold_light:
    alias: Exaustor com luz fria
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.exaustor_luz
        data:
          effect: very_cool
  hood_timer:
    alias: Exaustor durante dez minutos
    sequence:
      - action: number.set_value
        target:
          entity_id: number.exaustor_temporizador
        data:
          value: 10
```

Também pode utilizar um script numa rotina da aplicação Alexa, por exemplo com uma frase à sua escolha.

## Anúncios de voz

Nestes exemplos, `notify.alexa_media_kitchen` é um Echo chamado «Kitchen». Qualquer [automação](automations.pt.md) que envie uma notificação pode passar a reproduzir um anúncio de voz: basta substituir a última ação.

### Lembrete para lavar o filtro

```yaml
alias: Exaustor - lembrete para lavar o filtro
triggers:
  - trigger: numeric_state
    entity_id: sensor.exaustor_filtro
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "A eficiência do filtro de gorduras é de {{ states('sensor.exaustor_filtro') }} por cento: está na altura de o lavar."
      data:
        type: announce
```

### Exaustor esquecido ligado

O anúncio só é reproduzido durante o dia.

```yaml
alias: Exaustor - esquecido ligado
triggers:
  - trigger: state
    entity_id: fan.exaustor
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: O exaustor está ligado há duas horas.
      data:
        type: announce
```

## Se algo não funcionar

| Problema | O que fazer |
|---|---|
| A Alexa não encontra o exaustor | verifique se está exposto e volte a procurar os dispositivos |
| «O dispositivo não está a responder» | o exaustor está sem ligação ou a nuvem da Elica não responde: consulte `binary_sensor.exaustor_ligacao` |
| A Alexa aciona outro dispositivo | há dois nomes parecidos: mude o do exaustor |
| O nome antigo ainda funciona, mas o novo não | volte a procurar os dispositivos e elimine o antigo na aplicação Alexa |
| A percentagem não é a que disse | o exaustor passa para a velocidade imediatamente superior: há uma a cada 20 por cento, ou a cada 25 nos modelos de quatro velocidades |
| O Echo não fala | execute apenas a ação do anúncio no editor de automações; verifique o volume e se o modo «Não incomodar» está desativado |
