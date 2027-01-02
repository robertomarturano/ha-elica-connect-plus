# Encontrar os códigos de um exaustor

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md)

Cada função de um exaustor Elica é identificada por um número, o código, ao qual corresponde um valor. A integração já conhece os modelos 1 a 9. Se tiver outro exaustor, ou se quiser ativar uma função manualmente, basta encontrar o código uma vez e introduzi-lo nas opções.

## Códigos conhecidos

| Código | Significado | Valores |
|---|---|---|
| 5 | avarias | 0–255 |
| 6 | avarias do painel de comandos | 0–255 |
| 11 | tipo de placa de cozinha | 0–3 |
| 45 | calibração do sensor | 0–255 |
| 48 | perfil do motor | 0–2 |
| 53 | atuador | 0–4 |
| 64 | modo do ventilador | 1 manual, 4, 5 e 8 boost, 16, 20 e 24 automático, 129 desligamento retardado |
| 68 | primeiro temporizador do ventilador | minutos |
| 69 | temporizador da velocidade | minutos: 15 na velocidade 4, 5 na velocidade 5 |
| 70 | modo da luz | 0 manual, 1 automático |
| 71 | comando remoto | 0/1 |
| 72 | comandos remotos ativados | 0/1 |
| 80 | estilo do painel de comandos, só no modelo 6 | não descritos |
| 96 | luz principal | 0–100 |
| 97 | tom da luz principal | 0 quente, 100 frio |
| 100 | luz ambiente | 0–100 |
| 101 | tom da luz ambiente | 0–100 |
| 110 | velocidade do ventilador | 0–5 |
| 112 | qualidade do ar | de 1 excelente a 5 muito má |
| 128, 129, 130 | nível dos filtros de gorduras, de carvão e auxiliar | 0–100 |
| 131 | filtros em utilização | 1 só gorduras, 3 gorduras e carvão |
| 432 | temporizador de desligamento | minutos restantes |

Os códigos 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 e de 128 a 131, o significado do código 5 e os valores 5, 20, 24 e 129 do código 64 provêm da descrição do fabricante e não foram verificados. Os restantes foram verificados num Illusion.

## Pesquisar os códigos no registo

1. Em *Configuração → Dispositivos & serviços → Elica Connect Plus → Configurar → Suporte e discovery → Pesquisa de códigos*, ative **Pesquisa de códigos: anotar as alterações no registo**. Não é necessário reiniciar.
2. Abra *Configuração → Sistema → Logs*, escolha *Mostrar log completo* no menu ⋮ e procure `DISCOVERY`.
3. Altere **uma** só coisa com a aplicação ou com o telecomando. O registo mostra o código que mudou, por exemplo `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Os códigos de significado desconhecido têm a marca `[UNKNOWN]`.
4. Faça a alteração inversa para confirmar.
5. Introduza o código nas opções e desative a pesquisa de códigos, porque o registo cresce rapidamente.

## Pesquisar os códigos sem o registo

Transfira os diagnósticos a partir da página do dispositivo, altere uma coisa, volte a transferi-los e compare as secções `state_cache`. Os dados pessoais estão ocultos. Com a pesquisa de códigos ativada, `last_messages` contém também as últimas 50 mensagens do exaustor: os nomes e os números são visíveis, mas os textos e os identificadores não. Estas mensagens ficam apenas na memória, nunca no histórico, e desaparecem quando o Home Assistant é reiniciado.

## A ter em conta

- O exaustor só comunica a qualidade do ar (112) enquanto a mede, normalmente no modo automático. Até lá, o estado do sensor é *Desconhecido*.
- Nunca envie códigos desconhecidos para ver o que fazem: atuam sobre um aparelho real.

Encontrou um código ou verificou um modelo? Abra uma issue do tipo **Capability report**: será útil para todos.
