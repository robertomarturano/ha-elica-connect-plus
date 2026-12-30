# Temporizador

🇬🇧 [English](timer.md) · 🇮🇹 [Italiano](timer.it.md) · 🇩🇪 [Deutsch](timer.de.md) · 🇪🇸 [Español](timer.es.md) · 🇫🇷 [Français](timer.fr.md) · 🇳🇱 [Nederlands](timer.nl.md)

O temporizador desliga o motor do exaustor. É gerido pelo próprio exaustor, pelo que funciona mesmo que o Home Assistant seja reiniciado entretanto. Só foi testado num Illusion.

## A janela do temporizador

Abra a entidade do temporizador na página do exaustor ou num painel. Escolha horas e minutos, ou uma duração rápida (10, 20 ou 30 minutos, 1 ou 2 horas), e prima **Iniciar**. **Parar temporizador** anula-o. Para escolher outra duração, pare o temporizador e inicie-o de novo.

- **O motor tem de estar ligado.** Se definir o temporizador com o motor desligado, o exaustor anula-o assim que o motor arranca: por isso, o Home Assistant recusa-o e avisa.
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
