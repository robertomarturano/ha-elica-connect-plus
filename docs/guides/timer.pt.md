# Temporizador

![](../images/flags/gb.svg) [English](timer.md) · ![](../images/flags/it.svg) [Italiano](timer.it.md) · ![](../images/flags/de.svg) [Deutsch](timer.de.md) · ![](../images/flags/es.svg) [Español](timer.es.md) · ![](../images/flags/fr.svg) [Français](timer.fr.md) · ![](../images/flags/nl.svg) [Nederlands](timer.nl.md)

O temporizador desliga o motor do exaustor. Não depende do Home Assistant, pelo que continua mesmo que o Home Assistant seja reiniciado entretanto. Só foi testado num Illusion.

**Não confie apenas no temporizador quando sair de casa.** Se o exaustor estiver sem ligação à rede no momento em que o temporizador termina, o motor poderá parar com atraso ou não parar.

## A janela do temporizador

Abra a entidade do temporizador na página do exaustor ou num painel. Escolha horas e minutos, ou uma duração rápida (10, 20 ou 30 minutos, 1 ou 2 horas), e prima **Iniciar**. **Parar temporizador** anula-o. Para escolher outra duração, pare o temporizador e inicie-o de novo.

- **O motor tem de estar ligado.** Se definir o temporizador com o motor desligado, o exaustor anula-o assim que o motor arranca: por isso, o Home Assistant recusa-o e avisa.
- **Uma mudança de velocidade anula o temporizador.** Se mudar a velocidade no Home Assistant ou escolher o modo automático, o temporizador é novamente definido com os minutos restantes. Se não for possível, uma notificação avisa. Depois de uma mudança feita na aplicação ou no telecomando, tem de o definir de novo.
- A janela faz a contagem decrescente segundo a segundo. O exaustor só comunica minutos inteiros: o tempo apresentado é corrigido a cada uma das suas mensagens e o motor pode parar até um minuto antes da duração escolhida.
- Depois de **Iniciar** ou **Parar temporizador** pode aparecer «A aguardar confirmação…». Se o exaustor não confirmar o temporizador, a janela e uma notificação do Home Assistant avisam.
- Se a janela não abrir, recarregue a página (Ctrl+F5). O controlo numérico habitual do Home Assistant continua a funcionar.

## Nas automações

Utilize `number.set_value` na entidade do temporizador: de 1 a 240 minutos para o iniciar, 0 para o anular. `sensor.exaustor_fim_do_temporizador` contém a hora a que o motor para e é desconhecido sem um temporizador. Primeiro ligue o motor e depois defina o temporizador:

```yaml
alias: Exaustor ligado durante vinte minutos
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.exaustor
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.exaustor_temporizador
    data:
      value: 20
```
