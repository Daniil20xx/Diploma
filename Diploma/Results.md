
| №   | Целевой класс      | Конфигурация                    | natdiscovery                                  | свой скрипт                                   | tcpdump (сервер)                              | Статус      | Комментарий                                                                                                                                                                                                                      |
| --- | ------------------ | ------------------------------- | --------------------------------------------- | --------------------------------------------- | --------------------------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | EIM + APDF         | [EIM + APDF](#EIM%20+%20APDF)   | EIM + APDF                                    | EIM + APDF                                    | EIM + APDF                                    | изначальное | -                                                                                                                                                                                                                                |
| 2   | EIM + EIF          | [EIM + EIF](#EIM%20+%20EIF)     | EIM + EIF                                     | EIM + EIF                                     | EIM + EIF                                     | изначальное | Динамический EIF, только для UDP. EIF появляется только при наличии **обоих** EIN-правил: без srcnat EIN или без dstnat EIN результат EIM + APDF. Правило `forward accept connection-nat-state=ein-dnat` на результат не влияет. |
| 3   | EIM + ADF (точный) | [EIM + ADF](#EIM%20+%20ADF)     | EIM + EIF (смотреть по отдельности EIM + ADF) | EIM + EIF (смотреть по отдельности EIM + ADF) | EIM + EIF (смотреть по отдельности EIM + ADF) | невозможно  | можно реализовать только `IP -> IP`, а не `IP:port -> IP`                                                                                                                                                                        |
| 4   | ADM + EIF          | [ADM + EIF](#ADM%20+%20EIF)     | -                                             | -                                             | -                                             | невозможно  | -                                                                                                                                                                                                                                |
| 5   | ADM + ADF          | [ADM + ADF](#ADM%20+%20ADF)     | -                                             | -                                             | -                                             | невозможно  | -                                                                                                                                                                                                                                |
| 6   | ADM + APDF         | [ADM + APDF](#ADM%20+%20APDF)   | APM + APDF                                    | APM + APDF                                    | APM + APDF                                    | изначальное |                                                                                                                                                                                                                                  |
| 7   | APDM + EIF         | [APDM + EIF](#APDM%20+%20EIF)   | -                                             | -                                             | -                                             | невозможно  | -                                                                                                                                                                                                                                |
| 8   | APDM + ADF         | [APDM + ADF](#APDM%20+%20ADF)   | -                                             | -                                             | -                                             | невозможно  | -                                                                                                                                                                                                                                |
| 9   | APDM + APDF        | [APDM + APDF](#APDM%20+%20APDF) | APDM + APDF                                   | APDM + APDF                                   | APDM + APDF                                   | составное   | Иногда выдает поведение `EIM` или `ADM`. Но при увеличении правил `masquarade` поведение остается `APDM`. В моем случае при 15 правилах наблюдалось только поведение `APDM`                                                      |

### EIM + APDF

```
/ip/firewall/nat/add action=masquerade chain=srcnat out-interface=ether2
```

### EIM + EIF

```
/ip firewall nat
add action=endpoint-independent-nat chain=srcnat out-interface=ether2 protocol=udp
add action=endpoint-independent-nat chain=dstnat in-interface=ether2 protocol=udp
add chain=srcnat action=masquarade out-interface=ether2
```

### EIM + ADF

```
/ip firewall mangle
add chain=prerouting in-interface=ether1 action=add-dst-to-address-list address-list=contracted address-list-timeout=1m

/ip firewall nat
add action=endpoint-independent-nat chain=srcnat out-interface=ether2 protocol=udp

add action=endpoint-independent-nat chain=dstnat in-interface=ether2 protocol=udp src-address-list=contracted

add chain=srcnat action=masquarade out-interface=ether2
```

***!!!HINT:***
1. *Works **only** with `udp`*
2. *Behavior like `IP:IP`, not `IP:PORT:IP`*

### ADM + EIF

[Some summary](#Some%20summary)

### ADM + ADF

[Some summary](#Some%20summary)

### ADM + APDF

```
/ip firewall nat

add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/0 action=masquerade to-ports=0-3276
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/1 action=masquerade to-ports=3277-6553
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/2 action=masquerade to-ports=6554-9830
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/3 action=masquerade to-ports=9831-13107
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/4 action=masquerade to-ports=13108-16384
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/5 action=masquerade to-ports=16385-19661
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/6 action=masquerade to-ports=19662-22938
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/7 action=masquerade to-ports=22939-26215
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/8 action=masquerade to-ports=26216-29492
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/9 action=masquerade to-ports=29493-32769
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/10 action=masquerade to-ports=32770-36046
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/11 action=masquerade to-ports=36047-39323
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/12 action=masquerade to-ports=39324-42600
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/13 action=masquerade to-ports=42601-45877
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/14 action=masquerade to-ports=45878-49154
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/15 action=masquerade to-ports=49155-52431
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/16 action=masquerade to-ports=52432-55707
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/17 action=masquerade to-ports=55708-58983
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/18 action=masquerade to-ports=58984-62259
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:20/19 action=masquerade to-ports=62260-65535

add chain=srcnat action=masquerade protocol=!udp out-interface=ether2
```

OR 

```
/ip firewall nat

add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/0 action=masquerade to-ports=0-9362
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/1 action=masquerade to-ports=9363-18725
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/2 action=masquerade to-ports=18726-28087
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/3 action=masquerade to-ports=28088-37449
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/4 action=masquerade to-ports=37450-46811
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/5 action=masquerade to-ports=46812-56173
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:7/6 action=masquerade to-ports=56174-65535

add chain=srcnat action=masquerade protocol=!udp out-interface=ether2

```
### APDM + EIF

[Some summary](#Some%20summary)

### APDM + ADF

[Some summary](#Some%20summary)

### APDM + APDF

```
/ip firewall nat

add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/0 action=masquerade to-ports=0-3276
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/1 action=masquerade to-ports=3277-6553
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/2 action=masquerade to-ports=6554-9830
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/3 action=masquerade to-ports=9831-13107
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/4 action=masquerade to-ports=13108-16384
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/5 action=masquerade to-ports=16385-19661
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/6 action=masquerade to-ports=19662-22938
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/7 action=masquerade to-ports=22939-26215
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/8 action=masquerade to-ports=26216-29492
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/9 action=masquerade to-ports=29493-32769
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/10 action=masquerade to-ports=32770-36046
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/11 action=masquerade to-ports=36047-39323
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/12 action=masquerade to-ports=39324-42600
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/13 action=masquerade to-ports=42601-45877
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/14 action=masquerade to-ports=45878-49154
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/15 action=masquerade to-ports=49155-52431
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/16 action=masquerade to-ports=52432-55707
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/17 action=masquerade to-ports=55708-58983
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/18 action=masquerade to-ports=58984-62259
add chain=srcnat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses-and-ports:20/19 action=masquerade to-ports=62260-65535

add chain=srcnat action=masquerade protocol=!udp out-interface=ether2
```

***!!!HINT:***
1. *Works **only** with `udp`*
2. *Sometimes, can give EIM or ADM*


### Some summary 
Чтобы получить **ADM/APDF + EIF/ADF**, были предприняты следующие попытки:
- **Эксперимент 1: Скрещивание `masquerade` (ADM) и `endpoint-independent-nat` (EIF).**
    - _Действие:_ В `srcnat` ставился `masquerade` с классификатором, а в `dstnat` - `endpoint-independent-nat`.
    - _Результат:_ Пакеты дропались. Модуль `endpoint-independent-nat` ищет маппинги только в своей внутренней таблице (eim-nat), он не видит маппинги, созданные обычным `masquerade` (conntrack). В итоге тест выдавал таймауты и **APDF**.
        
- **Эксперимент 2: Использование `action=endpoint-independent-nat` с `per-connection-classifier=dst-address` в `srcnat`.**
    - _Действие:_ Попытка заставить EIN-модуль учитывать адрес назначения для создания разных портов.
    - _Результат:_ **EIM**. Модуль `endpoint-independent-nat` по своей архитектуре игнорирует любые классификаторы для маппинга. Он жестко привязывает один внешний порт к внутреннему IP:порту.
        
- **Эксперимент 3: Маркировка соединений (`connection-mark`) + разные пулы `to-ports`.**
    - _Действие:_ В `mangle` пакеты маркировались по `both-addresses-and-ports`, а в `srcnat` создавались правила `endpoint-independent-nat` с разными `to-ports` для каждой метки.
    - _Результат:_ **EIM**. Как только создавался первый маппинг для внутреннего IP:порта, все последующие пакеты (даже с другими метками) использовали этот же внешний порт. EIN игнорирует метки при создании маппинга.
        
- **Эксперимент 4: Маркировка пакетов (`packet-mark`) для `connection-state=new`.**
    - _Действие:_ Аналогично Эксперименту 3, но с использованием `packet-mark`.
    - _Результат:_ **EIM**. Модуль EIN снова проигнорировал маркировку пакетов, зафиксировав первый выданный порт.
    
- **Эксперимент 5: Использование статической связки `action=src-nat` + `action=dst-nat` вместо `masquerade`.**
    - *Действие:* В цепочке `srcnat` настраивался `action=src-nat` (с указанием внешнего IP в `to-addresses`), а в цепочке `dstnat` - парное правило `action=dst-nat`. Попытка разделить потоки по разным портам и обойти ограничения `masquerade`.
    - *Результат:* EIM. Роутер старается выдать тот же внешний порт, который использует клиент внутри сети, для всех внешних серверов, что тест определяет как EIM. 
