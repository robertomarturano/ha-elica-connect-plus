# Compatibilidade

![](../images/flags/gb.svg) [English](compatibility.md) · ![](../images/flags/it.svg) [Italiano](compatibility.it.md) · ![](../images/flags/de.svg) [Deutsch](compatibility.de.md) · ![](../images/flags/es.svg) [Español](compatibility.es.md) · ![](../images/flags/fr.svg) [Français](compatibility.fr.md) · ![](../images/flags/nl.svg) [Nederlands](compatibility.nl.md)

As versões e os modelos com que a integração funciona, e como foram verificados.

## Home Assistant

A integração funciona desde a versão 2026.7 até à versão estável atual. A versão mínima só aumenta mediante uma [decisão documentada](../decisions/ADR-0007-minimum-2026-7.md) (em inglês).

| Home Assistant | Verificação |
|---|---|
| De 2026.7 a 2026.11 | Todos os testes e importação de cada módulo |
| 2026.12 | Todos os testes, verificação rigorosa de tipos, importação de cada módulo e utilização com um exaustor real |

Versões verificadas: 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Para o Home Assistant de 2024.11 a 2026.6 existe a versão 1.0.0, sem correções, até à publicação da 2.0.0: nessa altura será removida.

## O que foi testado num exaustor real

Os testes decorrem desde 27 de dezembro de 2026 com um Elica Illusion e o Home Assistant 2026.12.3.

| Função | Estado |
|---|---|
| Início de sessão, leituras e atualizações em tempo real | verificados |
| Comandos, último teste completo com a versão 2.0.0-beta.8 | velocidades, modo automático, luz e tons executados e confirmados pelo exaustor, geralmente em 10 a 45 segundos, por vezes ao fim de mais de dois minutos; um comando enviado enquanto o exaustor restabelece a ligação pode perder-se ou ser recusado, e o Home Assistant avisa |
| Temporizador de desligamento | funciona com o motor já ligado e pode terminar cerca de um minuto antes; mantém-se quando se escolhe outra velocidade no Home Assistant. O exaustor anula, quando o motor arranca, um temporizador definido com o motor desligado, pelo que a integração o recusa |
| Deteção na rede doméstica | não testada, porque o exaustor já estava configurado |

## Exaustores

O número do modelo é o valor `index` que aparece em `model` nos diagnósticos. Só o modelo 7 foi verificado; os restantes seguem a descrição do fabricante.

| Modelo | Velocidades | Branco regulável | Luz ambiente | Qualidade do ar | Modo automático | Temporizador |
|---|---|---|---|---|---|---|
| 1 | 4 | sim | não | não | não | não |
| 2 | 5 | não | não | não | não | não |
| 3 | 5 | não | não | não | não | não |
| 4 | 5 | sim | sim | não | não | não |
| 5 | 5 | sim | sim | não | não | não |
| 6 | 5 | sim | não | não | não | não |
| **7**, Illusion | 5 | sim | sim | sim | sim | sim |
| 8 | 4 | não | não | não | não | não |
| 9 | 4 | não | não | não | não | não |

«Não» significa que a integração não ativa essa função automaticamente. Se o seu exaustor a tiver, encontre o código com o [guia para encontrar os códigos](../../custom_components/elica_connect_plus/DISCOVERY.pt.md), introduza-o nas opções e informe-nos.

Não são compatíveis os exaustores que não funcionam com a aplicação Elica Connect nem o purificador de ar Snap.

## Utilização com outros dispositivos e aplicações

| Elemento | Notas |
|---|---|
| Aplicação Elica Connect | pode ser utilizada ao mesmo tempo que a integração. As duas partilham o mesmo utilizador da nuvem, pelo que uma poderia interromper por instantes as atualizações em tempo real da outra, embora tal não tenha sido observado |
| Telecomando e botões do exaustor | funcionam sempre, e as respetivas alterações aparecem no Home Assistant |
| Mais do que um exaustor | cada um é configurado separadamente; o segundo é adicionado manualmente |
| Alexa, painéis e automações | consulte os [guias](../README.pt.md) |

## Rede

O exaustor precisa de Wi-Fi e de internet, uma vez que não permite controlo local. O Home Assistant tem de conseguir aceder a `cloudprod.elica.com` na porta 443 e a `cloudprodmqtt.elica.com` na porta 8883. Se a segunda ligação estiver bloqueada, tudo continua a funcionar, mas o Home Assistant só consulta as alterações a cada 30 segundos.

## Línguas

A interface, o README e os guias estão disponíveis em inglês, italiano, alemão, espanhol, francês, neerlandês e português europeu. Os textos em alemão, espanhol, francês, neerlandês e português não foram revistos por um falante nativo: as correções são bem-vindas.
