# Automações

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md)

Treze exemplos prontos a colar, um em cada bloco. Para os adicionar, aceda a *Configuração → Automatizações & cenários → Criar automatização → Criar automatização → ⋮ → Editar em YAML*.

<!-- index:start -->
**Índice**

1. [Antes de começar](#antes-de-começar)
2. [Valores que pode utilizar](#valores-que-pode-utilizar)
3. [Cozinhar](#cozinhar)
   1. [Ligar o exaustor ao cozinhar](#ligar-o-exaustor-ao-cozinhar)
   2. [Adaptar a velocidade à placa](#adaptar-a-velocidade-à-placa)
   3. [Desligar depois de cozinhar](#desligar-depois-de-cozinhar)
   4. [Mais dez minutos, com o temporizador do exaustor](#mais-dez-minutos-com-o-temporizador-do-exaustor)
4. [Qualidade do ar](#qualidade-do-ar)
   1. [Modo automático quando a qualidade do ar piora](#modo-automático-quando-a-qualidade-do-ar-piora)
   2. [Notificação quando a qualidade do ar continua muito má](#notificação-quando-a-qualidade-do-ar-continua-muito-má)
5. [Luz](#luz)
   1. [Acender e apagar a luz com o ventilador](#acender-e-apagar-a-luz-com-o-ventilador)
   2. [Luz de presença durante a noite](#luz-de-presença-durante-a-noite)
6. [Filtro](#filtro)
   1. [Lembrete para lavar o filtro](#lembrete-para-lavar-o-filtro)
7. [Segurança e avarias](#segurança-e-avarias)
   1. [Exaustor esquecido ligado](#exaustor-esquecido-ligado)
   2. [Desligar tudo quando não há ninguém em casa](#desligar-tudo-quando-não-há-ninguém-em-casa)
   3. [Exaustor sem ligação](#exaustor-sem-ligação)
   4. [Avaria](#avaria)
8. [A ter em conta](#a-ter-em-conta)
<!-- index:end -->

## Antes de começar

Os exemplos pressupõem um exaustor chamado «Exaustor» e o Home Assistant em português. Na sua instalação, os ID serão diferentes: pode consultá-los na página do dispositivo. Se a integração foi instalada antes da versão 2.0, que ainda não incluía o português, os ID estão em inglês e o do ventilador termina em `_fan`.

| Nos exemplos | O que é | De onde vem |
|---|---|---|
| `fan.exaustor` | o exaustor, com as velocidades e o modo automático | sempre presente |
| `light.exaustor_luz` | luz principal | sempre presente |
| `number.exaustor_temporizador` | minutos que faltam para o exaustor se desligar | exaustores com temporizador |
| `sensor.exaustor_qualidade_do_ar` | nível da qualidade do ar (excelente, boa…) | exaustores com este sensor |
| `sensor.exaustor_filtro` | eficiência do filtro de gorduras; 100 significa que está limpo | sempre presente |
| `binary_sensor.exaustor_ligacao` | indica se o exaustor está ligado à nuvem | sempre presente |
| `sensor.exaustor_codigo_de_avaria` | código de avaria; 0 significa que não há nenhuma | sensor desativado por predefinição: é necessário ativá-lo |
| `sensor.induction_hob_power` | potência da placa de cozinha, em watts | um sensor seu |
| `binary_sensor.kitchen_motion` | movimento na cozinha | um sensor seu |
| `notify.mobile_app_your_phone` | notificações no telemóvel | a aplicação do Home Assistant |

## Valores que pode utilizar

| Função | Valores |
|---|---|
| Velocidades predefinidas | `low`, `medium`, `high`, `intensive`, `boost`; também `auto`, se o exaustor tiver modo automático. Os exaustores de quatro velocidades não têm `intensive` |
| Percentagem | 20, 40, 60, 80, 100; com quatro velocidades, 25, 50, 75, 100. Com qualquer outro valor, é selecionada a velocidade imediatamente superior |
| Tons da luz | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, ou uma temperatura de cor de 2700 a 6500 K |
| Qualidade do ar | `excellent`, `good`, `fair`, `poor`, `very_poor`; o atributo `level` vai de 1 a 5 |
| Temporizador | de 0 a 240 minutos; 0 cancela-o |

## Cozinhar

### Ligar o exaustor ao cozinhar

```yaml
alias: Exaustor - ligar ao cozinhar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.exaustor
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.exaustor
    data:
      percentage: 40
```

### Adaptar a velocidade à placa

O exaustor passa para a velocidade máxima quando a placa funciona a alta potência e volta à média quando a potência baixa.

```yaml
alias: Exaustor - adaptar a velocidade à placa
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 2000
    for: "00:01:00"
    id: strong
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 1500
    for: "00:02:00"
    id: normal
conditions:
  - condition: state
    entity_id: fan.exaustor
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.exaustor
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Desligar depois de cozinhar

```yaml
alias: Exaustor - desligar depois de cozinhar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.exaustor
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.exaustor
```

### Mais dez minutos, com o temporizador do exaustor

O temporizador não depende do Home Assistant: continua mesmo que o Home Assistant seja reiniciado entretanto. Não utilize este exemplo em conjunto com o anterior. Ao definir o temporizador, o motor já tem de estar ligado: consulte [Temporizador](timer.pt.md).

```yaml
alias: Exaustor - mais dez minutos depois de cozinhar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.exaustor
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.exaustor
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.exaustor_temporizador
    data:
      value: 10
```

## Qualidade do ar

### Modo automático quando a qualidade do ar piora

O exaustor tem de ter modo automático. Muitos exaustores só comunicam a qualidade do ar enquanto a medem: com o ventilador desligado, o valor pode ser desconhecido e, nesse caso, esta automação não é acionada.

```yaml
alias: Exaustor - modo automático se a qualidade do ar piorar
triggers:
  - trigger: state
    entity_id: sensor.exaustor_qualidade_do_ar
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.exaustor
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.exaustor
    data:
      preset_mode: auto
```

### Notificação quando a qualidade do ar continua muito má

O estado do sensor de qualidade do ar é uma palavra. Para o comparar com um número, utilize o atributo `level`.

```yaml
alias: Exaustor - a qualidade do ar continua muito má
triggers:
  - trigger: numeric_state
    entity_id: sensor.exaustor_qualidade_do_ar
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Exaustor
      message: A qualidade do ar na cozinha está muito má há dez minutos. Abra uma janela.
```

## Luz

### Acender e apagar a luz com o ventilador

```yaml
alias: Exaustor - luz com o ventilador
triggers:
  - trigger: state
    entity_id: fan.exaustor
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.exaustor
    from: "on"
    to: "off"
    id: stopped
actions:
  - if:
      - condition: trigger
        id: started
    then:
      - action: light.turn_on
        target:
          entity_id: light.exaustor_luz
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.exaustor_luz
```

### Luz de presença durante a noite

```yaml
alias: Exaustor - luz de presença durante a noite
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.exaustor_luz
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.exaustor_luz
    data:
      brightness_pct: 30
      effect: very_warm
  - wait_for_trigger:
      - trigger: state
        entity_id: binary_sensor.kitchen_motion
        to: "off"
        for: "00:03:00"
    timeout: "00:30:00"
  - action: light.turn_off
    target:
      entity_id: light.exaustor_luz
```

## Filtro

### Lembrete para lavar o filtro

A notificação chega todos os sábados, mas só enquanto for necessário lavar o filtro. Depois da lavagem, reponha o indicador do filtro na aplicação Elica Connect ou com o telecomando.

```yaml
alias: Exaustor - lavar o filtro
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.exaustor_filtro
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Exaustor
      message: "A eficiência do filtro de gorduras é de {{ states('sensor.exaustor_filtro') }} por cento: está na altura de o lavar."
```

## Segurança e avarias

### Exaustor esquecido ligado

```yaml
alias: Exaustor - esquecido ligado
triggers:
  - trigger: state
    entity_id: fan.exaustor
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Exaustor
      message: O exaustor está ligado há duas horas.
```

### Desligar tudo quando não há ninguém em casa

```yaml
alias: Exaustor - desligar quando não há ninguém em casa
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.exaustor
  - action: light.turn_off
    target:
      entity_id: light.exaustor_luz
```

### Exaustor sem ligação

O sensor de ligação permite distinguir os dois casos: o exaustor está sem ligação ou a nuvem não responde.

```yaml
alias: Exaustor - sem ligação
triggers:
  - trigger: state
    entity_id: fan.exaustor
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Exaustor
      message: >-
        {% if is_state('binary_sensor.exaustor_ligacao', 'off') %}O exaustor ficou sem Wi-Fi ou sem corrente.
        {% else %}A nuvem da Elica não responde.{% endif %}
```

### Avaria

O significado dos códigos não é público: consulte o visor do exaustor ou a aplicação.

```yaml
alias: Exaustor - avaria
triggers:
  - trigger: numeric_state
    entity_id: sensor.exaustor_codigo_de_avaria
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Exaustor
      message: "O exaustor indica o código de avaria {{ states('sensor.exaustor_codigo_de_avaria') }}."
```

## A ter em conta

- **Lareiras e caldeiras.** Numa divisão com lareira, salamandra, caldeira ou esquentador a gás, um exaustor que expulsa o ar para o exterior pode aspirar os gases de combustão, que são tóxicos, de volta para a divisão. Nesse caso, só deve automatizar o arranque se a automação verificar primeiro que há uma janela aberta.
- **Exaustor sem ligação.** Enquanto as entidades estão indisponíveis, o Home Assistant ignora os comandos sem apresentar qualquer erro. Quando voltam a estar disponíveis, o seu estado também muda: utilize `from` e `to` para que a automação não seja acionada indevidamente, como no exemplo da luz.
- **Vários comandos seguidos** chegam ao exaustor um de cada vez e pela ordem em que foram enviados.
- **As velocidades intensivas duram pouco.** O próprio exaustor reduz a velocidade ao fim de alguns minutos; `sensor.exaustor_temporizador_da_velocidade` indica quantos faltam.
- **O telecomando e a aplicação** alteram as mesmas entidades, pelo que uma automação não consegue saber de onde veio o comando.
