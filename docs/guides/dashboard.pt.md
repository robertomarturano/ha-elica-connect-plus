# Painel

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md)

Cartões para o exaustor, do mais simples ao mais completo. Para os adicionar, escolha *Configurar painel → Adicionar cartão → Manual* e cole o YAML.

<!-- index:start -->
**Índice**

1. [Antes de começar](#antes-de-começar)
2. [Tudo num só cartão](#tudo-num-só-cartão)
3. [Tons da luz](#tons-da-luz)
4. [Temporizador](#temporizador)
   1. [Botões](#botões)
   2. [Minutos restantes](#minutos-restantes)
5. [Filtro e qualidade do ar](#filtro-e-qualidade-do-ar)
   1. [Estado do filtro num manómetro](#estado-do-filtro-num-manómetro)
   2. [Últimas doze horas](#últimas-doze-horas)
   3. [Crachá no topo da página](#crachá-no-topo-da-página)
6. [Problemas](#problemas)
   1. [Aviso quando o exaustor está sem ligação](#aviso-quando-o-exaustor-está-sem-ligação)
   2. [Detalhes](#detalhes)
7. [Botões redondos que mostram a velocidade ativa](#botões-redondos-que-mostram-a-velocidade-ativa)
8. [Se um cartão não funcionar](#se-um-cartão-não-funcionar)
<!-- index:end -->

## Antes de começar

Os exemplos pressupõem um exaustor chamado «Exaustor» e o Home Assistant em português. Na sua instalação, os ID serão diferentes: pode consultá-los na página do dispositivo. Se a integração foi instalada antes da versão 2.0, que ainda não incluía o português, os ID estão em inglês e o do ventilador termina em `_fan`.

Pode mudar os nomes dos botões, mas não os valores de `preset_mode` e `effect`, que estão indicados em [Automações](automations.pt.md#valores-que-pode-utilizar).

## Tudo num só cartão

Reúne as velocidades, a luz, a qualidade do ar e o filtro, utilizando apenas cartões incluídos no Home Assistant. Se o seu exaustor não medir a qualidade do ar, elimine o cartão correspondente.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.exaustor
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.exaustor_luz
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.exaustor_qualidade_do_ar
      - type: tile
        entity: sensor.exaustor_filtro
```

Para a segunda luz, copie o cartão *Mosaico* da luz e utilize `light.exaustor_luz_ambiente`. A partir do Home Assistant 2026.9, a funcionalidade `light-effect` acrescenta um menu com os tons.

## Tons da luz

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Muito quente
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.exaustor_luz
      data:
        effect: very_warm
  - type: button
    name: Quente
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.exaustor_luz
      data:
        effect: warm
  - type: button
    name: Neutro
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.exaustor_luz
      data:
        effect: neutral
  - type: button
    name: Frio
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.exaustor_luz
      data:
        effect: cool
  - type: button
    name: Muito frio
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.exaustor_luz
      data:
        effect: very_cool
```

## Temporizador

O motor já tem de estar ligado. A entidade do temporizador também abre uma janela com a contagem decrescente: consulte [Temporizador](timer.pt.md).

### Botões

```yaml
type: horizontal-stack
cards:
  - type: button
    name: 5 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.exaustor_temporizador
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.exaustor_temporizador
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.exaustor_temporizador
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.exaustor_temporizador
      data:
        value: 30
  - type: button
    name: Cancelar
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.exaustor_temporizador
      data:
        value: 0
```

### Minutos restantes

Este cartão só aparece enquanto o temporizador está em contagem e permite acrescentar ou retirar minutos.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.exaustor_temporizador
    above: 0
card:
  type: tile
  entity: number.exaustor_temporizador
  name: Minutos restantes
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filtro e qualidade do ar

### Estado do filtro num manómetro

```yaml
type: gauge
entity: sensor.exaustor_filtro
name: Filtro de gorduras
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Últimas doze horas

```yaml
type: history-graph
title: Exaustor e qualidade do ar
hours_to_show: 12
entities:
  - entity: fan.exaustor
  - entity: sensor.exaustor_qualidade_do_ar
```

### Crachá no topo da página

Escolha *Configurar painel → Adicionar crachá → Manual* e cole o YAML. O crachá só é visível enquanto o exaustor está ligado.

```yaml
type: entity
entity: sensor.exaustor_qualidade_do_ar
visibility:
  - condition: state
    entity: fan.exaustor
    state: "on"
```

## Problemas

### Aviso quando o exaustor está sem ligação

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.exaustor_ligacao
    state: "off"
card:
  type: markdown
  content: "O exaustor está **sem ligação**: verifique a ligação Wi-Fi do aparelho."
```

### Detalhes

Algumas destas entidades estão desativadas por predefinição ou só existem em certos exaustores: elimine as linhas das que não tiver.

```yaml
type: entities
title: Detalhes do exaustor
entities:
  - entity: binary_sensor.exaustor_ligacao
  - entity: sensor.exaustor_temporizador_da_velocidade
  - entity: sensor.exaustor_velocidade
  - entity: sensor.exaustor_filtro_de_carvao
  - entity: sensor.exaustor_codigo_de_avaria
```

## Botões redondos que mostram a velocidade ativa

Necessitam do *button-card*, disponível no HACS. O exemplo contém um só botão: copie-o para dentro de um `horizontal-stack` e altere o nome, o ícone e `boost` nos dois sítios. Para um tom da luz, utilize `light.exaustor_luz`, `attributes.effect` e `light.turn_on` com `effect`.

```yaml
type: custom:button-card
entity: fan.exaustor
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.exaustor
  data:
    preset_mode: boost
state:
  - operator: template
    value: "[[[ return entity.attributes.preset_mode === 'boost' ]]]"
    styles:
      card:
        - background-color: "#ff5722"
      icon:
        - color: white
styles:
  card:
    - border-radius: 50%
    - height: 90px
    - width: 90px
  icon:
    - width: 36px
  name:
    - font-size: 11px
```

## Se um cartão não funcionar

| O que vê | Porquê |
|---|---|
| «Entidade não encontrada» | o ID é diferente ou a entidade está desativada |
| Falta uma velocidade | os exaustores de quatro velocidades não têm `intensive`; `auto` tem de ser ativado nas opções ou reconhecido pelo modelo |
| Faltam os tons | o exaustor não tem branco regulável ou o respetivo código não está definido nas opções |
| A qualidade do ar aparece como «Desconhecido» | o exaustor não a está a medir neste momento |
| Tudo aparece como «Indisponível» | o exaustor está sem ligação ou a nuvem não responde: consulte o sensor de ligação |
