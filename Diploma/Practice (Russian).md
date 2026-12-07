
### Table of Contents

- [[#Overview|Overview]]
- [[#Настроим Private Network A:|Настроим Private Network A:]]
	- [[#Настроим Private Network A:#MicroTik 1|MicroTik 1]]
		- [[#MicroTik 1#MicroTik 1|MicroTik 1]]
	- [[#Настроим Private Network A:#Host 1 (Linux)|Host 1 (Linux)]]
- [[#Настроим Private Network B:|Настроим Private Network B:]]
	- [[#Настроим Private Network B:#MicroTik 2|MicroTik 2]]
	- [[#Настроим Private Network B:#Host 2 (Linux)|Host 2 (Linux)]]
	- [[#Настроим Private Network B:#Соединяем MicroTik 1 и MicroTik 2|Соединяем MicroTik 1 и MicroTik 2]]
		- [[#Соединяем MicroTik 1 и MicroTik 2#MicroTik 1|MicroTik 1]]
		- [[#Соединяем MicroTik 1 и MicroTik 2#MicroTik 2|MicroTik 2]]
		- [[#Соединяем MicroTik 1 и MicroTik 2#Проверяем соединение между MicroTik 1 и MicroTik 2|Проверяем соединение между MicroTik 1 и MicroTik 2]]
		- [[#Соединяем MicroTik 1 и MicroTik 2#Проверяем, что NAT работает|Проверяем, что NAT работает]]
- [[#Public Host|Public Host]]
- [[#Установим Coturn на PublicHost|Установим Coturn на PublicHost]]
- [[#Настроим Coturn|Настроим Coturn]]
- [[#Настроим STUN сервер|Настроим STUN сервер]]
	- [[#Настроим STUN сервер#Настроить Coturn на Host1|Настроить Coturn на Host1]]
- [[#Установка Wireshark|Установка Wireshark]]
- [[#Проанализируем пакеты с помощью Wireshark (STUN)|Проанализируем пакеты с помощью Wireshark (STUN)]]
	- [[#Проанализируем пакеты с помощью Wireshark (STUN)#Проанализируем STUN|Проанализируем STUN]]
		- [[#Проанализируем STUN#Binding Request|Binding Request]]
			- [[#Binding Request#Message Type|Message Type]]
			- [[#Binding Request#Message Length|Message Length]]
			- [[#Binding Request#Message Cookie|Message Cookie]]
			- [[#Binding Request#Transaction ID|Transaction ID]]
		- [[#Проанализируем STUN#Binding Success Response|Binding Success Response]]
			- [[#Binding Success Response#Attributes|Attributes]]
- [[#Настроим TURN сервер|Настроим TURN сервер]]
- [[#Проанализируем пакеты с помощью Wireshark (TURN)|Проанализируем пакеты с помощью Wireshark (TURN)]]
	- [[#Проанализируем пакеты с помощью Wireshark (TURN)#Wireshark Packets|Wireshark Packets]]
			- [[#Binding Success Response#Allocate Request|Allocate Request]]
			- [[#Binding Success Response#Allocate Error Response|Allocate Error Response]]
			- [[#Binding Success Response#Allocate Request|Allocate Request]]
			- [[#Binding Success Response#Allocate Success Response|Allocate Success Response]]
			- [[#Binding Success Response#Refresh Request|Refresh Request]]
			- [[#Binding Success Response#Refresh Responce|Refresh Responce]]
			- [[#Binding Success Response#Channel-Bind Request|Channel-Bind Request]]
			- [[#Binding Success Response#Channel-Bind Success Responce|Channel-Bind Success Responce]]
			- [[#Binding Success Response#CreatePermission Request|CreatePermission Request]]
			- [[#Binding Success Response#CreatePermission Success Response|CreatePermission Success Response]]
			- [[#Binding Success Response#TURN ChannelData Message|TURN ChannelData Message]]
	- [[#Проанализируем пакеты с помощью Wireshark (TURN)#Overview Diagrams|Overview Diagrams]]
		- [[#Overview Diagrams#Фаза 1: Allocation on the TURN server|Фаза 1: Allocation on the TURN server]]
		- [[#Overview Diagrams#Фаза 2:  Address exchange via the signaling server|Фаза 2:  Address exchange via the signaling server]]
		- [[#Overview Diagrams#Фаза 3: Permissions and channel binding|Фаза 3: Permissions and channel binding]]
		- [[#Overview Diagrams#Фаза 4: Media exchange|Фаза 4: Media exchange]]
		- [[#Overview Diagrams#Фаза 5: Keep-alive и teardown|Фаза 5: Keep-alive и teardown]]
- [[#NAT filtering и mapping|NAT filtering и mapping]]

### Overview
В виртуальной среде мы будем настраивать следующий стенд:
![Pasted image 20261101183745](images/Pasted%20image%2020261101183745.png)

### Настроим Private Network A:

#### MicroTik 1
MicroTik 1 является роутером для внутренней подсети, так что у него должно быть 2 интерфейса:
1) первый для локальной сети
2) второй для выхода в интернет
Для маршрутизации трафика настроем NAT

##### MicroTik 1
С помощью команды узнаем какие интерфейсы есть у нас MicroTik:

```python
interface/print
```

![Pasted image 20261101150146](images/Pasted%20image%2020261101150146.png)

`ether1` - наша локальная сеть. В настройках MicroTik данный интерфейс имеет локальный сегмент **host1**.
![Pasted image 20261101150804](images/Pasted%20image%2020261101150804.png)

`ether2` - публичная сеть. В настройках MicroTik данный интерфейс имеет локальный сегмент **network**.
![Pasted image 20261101150931](images/Pasted%20image%2020261101150931.png)

Добавляем на интерфейс для локальной сети пул адресов и указываем шлюз `192.168.1.1`. 

```python
ip/address/add address=192.168.1.1/24 interface=ether1
ip/address/print
```

![Pasted image 20261101151335](images/Pasted%20image%2020261101151335.png)

#### Host 1 (Linux)
В настройках виртуальной машины **Network Adapter** установлен в **LAN Segment** и выбран сегмент `host1`
![Pasted image 20261101153639](images/Pasted%20image%2020261101153639.png)

Открываем настройки подключения к сети:
![Pasted image 20261101152935](images/Pasted%20image%2020261101152935.png)

Переходим к настройкам проводного подключения:
![Pasted image 20261101152950](images/Pasted%20image%2020261101152950.png)

Открываем настройки IPv4:
![Pasted image 20261101153003](images/Pasted%20image%2020261101153003.png)

В метод IPv4 указываем "вручную". 
**Адрес:** `192.168.1.10`
**Маска сети:** `255.255.255.0`
**Шлюз:** `192.168.1.1`

Применяем изменения:
![Pasted image 20261101153209](images/Pasted%20image%2020261101153209.png)

После этого перезапускаем службу `NetworkManager`:
![Pasted image 20261101153709](images/Pasted%20image%2020261101153709.png)

Проверяем, что соединение с MicroTik 1 существует с помощью команды `ping`:
![Pasted image 20261101153812](images/Pasted%20image%2020261101153812.png)

![Pasted image 20261101162202](images/Pasted%20image%2020261101162202.png)
В моем случае ping проходит, значит все настроено верно. 


### Настроим Private Network B:

#### MicroTik 2
MicroTik 2 является роутером для внутренней подсети, так что у него должно быть 2 интерфейса:
1) первый для локальной сети
2) интерфейс для выхода в интернет
Для маршрутизации трафика настроем NAT

Как и в случае с MicroTik 1, у нас имеется 2 интерфейса: 
`ether1` - локальная сеть (host2).  
`ether2` - публичная сеть (network). 

```python
interface/print
```

![Pasted image 20261101154342](images/Pasted%20image%2020261101154342.png)

Добавляем пул адресов на интерфейс `ether1`:

```python
ip/address/add address=192.168.1.1/24 interface=ether1
ip/address/print
```

![Pasted image 20261101154609](images/Pasted%20image%2020261101154609.png)

#### Host 2 (Linux)
Убеждаемся, что в настройках виртуальной машины **Host 2** правильно настроен интерфейс: 
![Pasted image 20261101155047](images/Pasted%20image%2020261101155047.png)

Так как на **Host 1** мы настроили статический адрес с помощью графической оболочки, на **Host 2** сделаем это с помощью терминала:

С помощью команды `ip -c a` узнаем интерфейсы:
![Pasted image 20261101155452](images/Pasted%20image%2020261101155452.png)
Нас интересует интерфей1с **ens33**. Сейчас на нем нет ip.

Открываем файл `00-installer-config.yaml`:
```bash
sudo nano /etc/netplan/00-installer-config.yaml 
```

Так как мы используем статический IPv4, то отключаем `dhcp` на IPv4 и IPv6.
Добавляем адрес `192.168.1.10` и указываем маску подсети с помощью `/24`.
Добавляем информацию о шлюзе с помощью `routes`. Добавляем информацию о том, какому демону передать управление сетью, в нашем случае **NetworkManager**.

В конце должен получиться следующее содержание файла
![Pasted image 20261101161148](images/Pasted%20image%2020261101161148.png)

```python
network:
  ethernets:
    ens33:
      dhcp4: false
      dhcp6: false
      match:
        macaddress: 00:0c:29:a4:ff:53
      set-name: ens33
      addresses:
        - 192.168.1.10/24
      routes:
        - to: default
          via: 192.168.1.1
  version: 2
```
*!!! Важно, чтобы `macaddress` совпадал с macaddress сетевой карты (команда `ip -c a`)* 

Применяем изменения с помощью команды:
```bash
sudo netplan apply
```
![Pasted image 20261101161206](images/Pasted%20image%2020261101161206.png)

Проверяем, что ip адрес появился: 
![Pasted image 20261101161828](images/Pasted%20image%2020261101161828.png)

Проверяем, что microtik и linux имеют соединение:

Linux:
![Pasted image 20261101161945](images/Pasted%20image%2020261101161945.png)

MicroTik:
![Pasted image 20261101162040](images/Pasted%20image%2020261101162040.png)


#### Соединяем MicroTik 1 и MicroTik 2

##### MicroTik 1
Добавляем ip адреса на интерфейс `ether2`:

```python
ip/address/add address=203.0.113.1/24 interface=ether2
ip/address/print
```

![Pasted image 20261101170155](images/Pasted%20image%2020261101170155.png)

Теперь настроим NAT:

```python
/ip/firewall/nat/add action=masquerade chain=srcnat out-interface=ether2
```

![Pasted image 20261101171534](images/Pasted%20image%2020261101171534.png)

- `/ip/firewall/nat/add`: добавить новое правило NAT.
- `action=masquerade`: заменить исходный IP-адрес пакета на IP-адрес выходного интерфейса. Если необходимо, также изменить порт.
- `chain=srcnat`: применять правило к исходящему трафику, то есть менять адрес отправителя.
- `out-interface=ether2`: применять правило только к пакетам, которые выходят через интерфейс ether2.

##### MicroTik 2

Добавляем ip адреса на интерфейс `ether2`:

```python
ip/address/add address=203.0.113.2/24 interface=ether2
ip/address/print
```

![Pasted image 20261101172018](images/Pasted%20image%2020261101172018.png)

Теперь настроим NAT:

```python
/ip/firewall/nat/add action=masquerade chain=srcnat out-interface=ether2
```

![Pasted image 20261101172059](images/Pasted%20image%2020261101172059.png)

##### Проверяем соединение между MicroTik 1 и MicroTik 2
Проверяем, что **MicroTik1** и **MicroTik2** соединяются c помощью команды `ping`:

**MicroTik1** ping:
![Pasted image 20261101172653](images/Pasted%20image%2020261101172653.png)

**MicroTik2** ping:
![Pasted image 20261101172725](images/Pasted%20image%2020261101172725.png)

Ping проходит, а значит соединение есть. 

##### Проверяем, что NAT работает

Попробуем пропинговать MicroTik2 с Host1 и после MicroTik1 с Host2.

**Host1:**
![Pasted image 20261101173008](images/Pasted%20image%2020261101173008.png)

**Host2:**
![Pasted image 20261101173050](images/Pasted%20image%2020261101173050.png)
**Ping** проходит, значит **NAT** работает. 


### Public Host

В настройках виртуальной машины в **Network Adapter** ставим натсройки **LAN segment** как `network`:
![Pasted image 20261101173559](images/Pasted%20image%2020261101173559.png)

В настройках **Public Host** ставим статический адрес:

![Pasted image 20261101173724](images/Pasted%20image%2020261101173724.png)

Пробуем пропинговать **Microtik1** и **Microtik2**:
![Pasted image 20261101173831](images/Pasted%20image%2020261101173831.png)

Попробуем с **Host1** пропинговать **PublicHost**:
![Pasted image 20261101173949](images/Pasted%20image%2020261101173949.png)

Попробуем с **Host2** пропинговать **PublicHost**:
![Pasted image 20261101174241](images/Pasted%20image%2020261101174241.png)

Попробуем с **PublicHost** пропинговать **Host1**/**Host2**:
![Pasted image 20261101174329](images/Pasted%20image%2020261101174329.png)
*Network Unreachable.*

### Установим Coturn на PublicHost
Для скачивания нам понадобиться реальный выход в интернет.
Для этого заходим в настройки виртуальной машины и добавляем еще один сетевой адаптер:
![Pasted image 20261101174645](images/Pasted%20image%2020261101174645.png)

Оставим его в режиме NAT:
![Pasted image 20261101174724](images/Pasted%20image%2020261101174724.png)


Внутри виртуальной машины проверяем, что появился доступ в интернет c помощью пинга:

```bash
ping 8.8.8.8
```

![Pasted image 20261101174810](images/Pasted%20image%2020261101174810.png)

Теперь устанавливаем `coutun`:

```bash
sudo apt update
sudo apt install coturn
```

![Pasted image 20261101175157](images/Pasted%20image%2020261101175157.png)

После успешной установки, можно удалить сетевой адаптер:
![Pasted image 20261101175354](images/Pasted%20image%2020261101175354.png)

### Настроим Coturn
Разрешим запускать `turnserver` автоматически как системную службу при загрузке Ubuntu. Для этого отредактируем файл `/etc/default/coturn` и расскоментируем следующую строку:
![Pasted image 20261101180025](images/Pasted%20image%2020261101180025.png)

### Настроим STUN сервер

На **PublicHost** откроем `/etc/turnserver.conf` и добавим туда следующие настройки:

```python
listening-ip=203.0.113.10
listening-port=3478
fingerpring
```

`listening-ip`: указываем ip, с которого будем принимать запросы.
`listening-port`: указываем порт, на который будут приходить запросы

открываем порты в фаерволе:

```bash
sudo ufw allow 3478/udp
sudo ufw allow 3478/tcp
```

![Pasted image 20261101181339](images/Pasted%20image%2020261101181339.png)

Перезапускаем `coturn` с помощью команды:
```bash
sudo systemctl restart coturn
```

#### Настроить Coturn на Host1

В настройках виртуальной машины добавляем сетевой адаптер с типом NAT:
![Pasted image 20261101182248](images/Pasted%20image%2020261101182248.png)

Установим **coturn**:

```bash
sudo apt update
sudo apt install coturn
```

![Pasted image 20261101182549](images/Pasted%20image%2020261101182549.png)

Удаляем сетевой адаптер:
![Pasted image 20261101182638](images/Pasted%20image%2020261101182638.png)

Выполним запрос к внешнему серверу (STUN):

```bash
turnutils_stunclient -p 3478 203.0.113.10
```

![Pasted image 20261101182912](images/Pasted%20image%2020261101182912.png)

Можно заметить, что **STUN сервер** выдал нам наш публичный ip и port, который присвоил NAT, который настроен на **MicroTik1**.

### Установка Wireshark
Установим Wireshark для того, чтобы восстановить хронологию соединения и отправки пакетов.  Процесс установки wireshark на все хосты ubuntu един. 

```bash
sudo apt install wireshark
```

Выбираем "Да":
![Pasted image 20261109154746](images/Pasted%20image%2020261109154746.png)

### Проанализируем пакеты с помощью Wireshark (STUN)
#### Проанализируем STUN
С помощью команды `ip -c a` узнаем название интерфейса. В моем случае это `ens33`:
![Pasted image 20261109155344](images/Pasted%20image%2020261109155344.png)

Запускаем **wireshark** с правами администратора:
![Pasted image 20261109155213](images/Pasted%20image%2020261109155213.png)

Выбираем интерфейс `ens33`:
![Pasted image 20261109155634](images/Pasted%20image%2020261109155634.png)

Начинается захват пакетов:
![Pasted image 20261109155706](images/Pasted%20image%2020261109155706.png)

В новом терминале отправляем запрос к STUN серверу:

```bash
turnutils_stunclient -p 3478 203.0.113.10
```

![Pasted image 20261109155755](images/Pasted%20image%2020261109155755.png)

Возвращаемся в Wireshark и фильтруем пакеты по ip stun сервера:

```wireshark
ip.addr == 203.0.113.10
```

![Pasted image 20261109155956](images/Pasted%20image%2020261109155956.png)

Мы видим два пакета. Давайте проанализируем их ближе:

##### Binding Request 
Первый пакет отправляет клиент. Он называется `Binding Request`.
![Pasted image 20261109160334](images/Pasted%20image%2020261109160334.png)
![Pasted image 20261109161754](images/Pasted%20image%2020261109161754.png)

Пакет STUN состоит следующим образом:
![Pasted image 20261109160917](images/Pasted%20image%2020261109160917.png)
Source: https://www.rfc-editor.org/info/rfc8489/#section-5

Первые два бита `00` говорят о том, что перед нами STUN пакет. 

###### Message Type
Следующие 14 бит - это **STUN Message Type**. Это тип сообщения. Он разделен на класс (2 бита) и метод (12 бит). 
![Pasted image 20261109165443](images/Pasted%20image%2020261109165443.png)
Source: https://www.rfc-editor.org/info/rfc8489/#section-5

**Classes**
Два бита класса определяют направление и суть транзакции (запрос это, ответ или просто уведомление):
	-- **0b00** (Request): Клиент отправляет запрос серверу, ожидая обязательного ответа.
	-- **0b01** (Indication): Сообщение отправляется в одну сторону без ожидания ответа (например, для поддержания NAT-сессии: Keep-Alive).
	-- **0b10** (Success Response): Сервер подтверждает успешную обработку запроса и возвращает данные (например, ваш публичный IP).
	-- **0b11** (Error Response): Сервер сообщает, что что-то пошло не так.

**Methods**
В чистом STUN базовым является всего один метод:
	-- **0x001** (Binding): Запрос на определение внешнего адреса.

Если STUN расширяется до протокола TURN (RFC 8656, используется для ретрансляции трафика через прокси-сервер), добавляются новые методы:
	-- **0x003** (Allocate): Запрос на выделение реле-адреса на сервере.
	-- **0x004** (Refresh): Продление времени жизни выделенного адреса.
	-- **0x006** (Send): Отправка данных через сервер.
	-- **0x007** (Data): Получение данных от сервера.
	-- **0x009** (CreatePermission): Запрос прав на обмен данными с конкретным пиром.

**Message Method Assigment**
Это бит, который говорит о том, что мы используем официальные задокументированные метода или специфичные и сторонние. 
Бит 0 говорит, что мы используем официальный стандарт, а 1 наоборот. 

В нашем случае Message Class: **00**, а значит мы отправили `Request` класс.
Метод у нас `0x001`, то есть `Binding`.
Message Method Assigment у нас равен 0, а значит мы используем официальный стандарт, поэтому wireshark определил, что у нас `Binding Request`

###### Message Length
**Message Length** определяет длину **только дополнительной информации (атрибутов)**, которая идет сразу после основной секции 20-байтового заголовка.
В нашем случае длина равна 0, так как у нас нет секции с дополнительной информацией. 

###### Message Cookie
Фиксированное значение `0x2112A442` в сетевом порядке байтов. Это помогает отличать `STUN` от других протоколов.

###### Transaction ID
96-битный идентификатор, уникально определяющий запрос/ответ. Это помогает определять пары запросов и ответов.
Его генерирует пользователь случайным образом и отправляет запрос на сервер. Сервер, когда отправляет ответ, использует тот же самый transaction id. Когда пользователь получает ответ от сервера, он может сделать точное соответствие между запросом и ответом. 

##### Binding Success Response
В ответе мы можем заметить, что:
**Message Type**:
- Classs: `0x10` -  Success Response
- Method: `0x001` - Binding (он единственный для STUN)
**Message Length**: равен 36 байтам, потому что появилось поле Attributes.
**Message Transaction ID**: равен `136137a7cf6942644904ef50`, что равно Message Transaction ID запроса. То есть сервер отправил тот же Message Transaction ID, что сгенерировал пользователь. 
![Pasted image 20261109171830](images/Pasted%20image%2020261109171830.png)

###### Attributes
В ответе появилось поле Attributes. Давайте рассмотрим его подробнее:
![Pasted image 20261109172744](images/Pasted%20image%2020261109172744.png)
Source: https://www.rfc-editor.org/info/rfc8489/#section-14

На верхнем уровне каждый атрибут имеет фиксированную структуру:
	- **Attribute Type** (16 бит / 2 байта): Идентификатор типа.
	- **Length** (16 бит / 2 байта): Длина только поля Value в байтах.
	- **Value** (переменная длина): Полезная нагрузка.

Внутри 16-битного поля Attribute Type заложены важные правила для программы:
	- **Бит 0** (Comprehension): Определяет, что делать, если тип неизвестен. 
		- 0 означает "Required" -  обязательный атрибут к прочтению. Если его невозможно прочитать, пакет считается сломанным. 
		- 1 означает "Optional" - дополнительный атрибут можно проигнорировать, поэтому если его не получается прочитать, то его можно просто пропустить.
	- **Бит 1** (Assignment): 
		- 0 означает "IETF Review" (Официальный стандарт из RFC). 
		- 1 означает "Vendor-specific" (Кастомный атрибут от конкретного производителя).
	- **Биты 2-15** (14 бит): Порядковый номер самого атрибута.

2. Разбор реального дампа из Wireshark

В нашем случае сервер отправил ответ с двумя атрибутами: 
1) Атрибут XOR-MAPPED-ADDRESS
2) Атрибут SOFTWARE

**Атрибут XOR-MAPPED-ADDRESS**:
В дампе пришел тип атрибута `0x0020`. В двоичном виде это `0000 0000 0010 0000`.
- **Самый первый бит равен 0**, это значит, что данный атрибут **обязателен к прочтению**. 
- **Второй бит равен 0**, который означает, что атрибут является официальным из стандарта RFC.
- **Биты 2-15** хранят числовой код `0x0020`. Для программы это четкий сигнал: «Внутри лежат замаскированные порт и IP-адрес».  
- **Length** (Длина): Равна 8. Это значит, что полезные данные в поле Value занимают ровно 8 байт.  
- **Value** (Значение): Содержит информацию о версии протокола IPv4 (`0x01`), а также скрытые с помощью маски XOR порт и IP-адрес.  
- **Расшифровка порта**: В пакете передаются байты `e00b`. Чтобы узнать реальный порт, программа делает операцию XOR со старшими байтами Magic Cookie (`0x2112`). Результат `0xe00b` XOR `0x2112` дает реальный порт **49433**.  
- **Расшифровка IP**: В пакете передаются байты `ea12d543`. Программа делает операцию XOR со всем Magic Cookie (`0x2112A442`). Результат `0xea12d543` XOR `0x2112A442` дает чистый IP-адрес **203.0.113.1**.

**Атрибут SOFTWARE:**
В дампе пришел тип атрибута `0x8022`. В двоичном виде это` 1000 0000 0010 0010`.
- **Самый первый бит равен 1**, это значит, что данный атрибут **является необязательным**. Если бы наше приложение было старым и не знало этот атрибут, оно бы просто пропустило его и продолжило работу.
- **Второй бит равен 0**, который означает, что атрибут является **официальным из стандарта RFC**.
- **Биты 2-15 хранят** числовой код `0x0022`. По этому коду программа понимает, что внутри лежит текстовое название программного обеспечения.
- **Length 20**: Это означает, что полезные данные в поле Value занимают ровно 20 байт.
- **Value**: Содержит чистый текст "Coturn-4.6.1 'Gorst'". Так как длина текста составляет ровно 20 байт и без остатка делится на 4, серверу не пришлось добавлять в конец пустые байты для выравнивания.

### Настроим TURN сервер

Аналогично скачиванию клиента **cuturn** на **host1** в разделе [Настроить Coturn на Host1](#Настроить%20Coturn%20на%20Host1) скачиваем клиент на **host2**.

На **PublicHost** меняем конфигурацию turn сервера: 

```bash
sudo nano /etc/turnserver.conf 
```

```conf
listening-ip=203.0.113.10
listening-port=3478
fingerpring

# Add Relay port range 
min-port=49000
max-port=50000
lt-cred-mech
realm=testturnserver
```

![](images/Pasted%20image%2020261110172403.png)

Мы добавили пару новых полей: 
**Min-port** и **Max-port** определяют диапазон портов, которые будут выдаваться пользователям. 

**lt-cred-mech** расшифровывается как **Long-Term Credential Mechanism** - механизм долговременных учётных данных. Простыми словами: включает проверку логина и пароля клиента при подключении к TURN серверу.

**realm** - это область аутентификации (Authentication Realm). Простыми словами, название области, к которой относятся учётные данные.

После обновляем правила firewall, чтобы пропускать трафик на нужные порты.

```bash
sudo ufw allow 49000:50000/udp
```

![](images/Pasted%20image%2020261110162214.png)

Теперь добавим пользователей. 

```bash
sudo turnadmin -a -u host1 -p password123 -r testturnserver
sudo turnadmin -a -u host2 -p password123 -r testturnserver
```

![](images/Pasted%20image%2020261110172733.png)
![](images/Pasted%20image%2020261110172928.png)
Перезапускаем `coturn` службу:

``` bash
sudo systemctl restart coturn
```

![](images/Pasted%20image%2020261110162354.png)

Проверяем, что служба запущена без ошибок и работает:

![](images/Pasted%20image%2020261110162528.png)

Чтобы проверить работоспособность TURN сервер, воспользуемся той же утилитой `turnutils_uclient` - эта команда имитирует звонок/чат и начинает непрерывно слать TURN-пакеты.

```bash
turnutils_uclient -y -u host1 -w password123 -p 3478 203.0.113.10
```

Разберем, что здесь происходит:
Флаг `-y` говорит, что не нужно указывать, кому отправлять пакеты. Утилита сама создаст пару клиентов и свяжет их между собой через TURN. Трафик гарантированно пойдет через Relay в обе стороны.

`-u host1 -w password123` указываем пользователя, которого создали на turn сервере. 

`-p 3478 203.0.113.10` указываем порт и адрес TURN сервера. 

![](images/Pasted%20image%2020261111182405.png)

Можно заметить, что все работает. 

### Проанализируем пакеты с помощью Wireshark (TURN)

#### Wireshark Packets

Запускаем **wireshark** на **Host1** и выбираем внутренний интерфейс:

![](images/Pasted%20image%2020261111182539.png)

В терминале запускаем `turnutils_uclient` утилиту в формате **client-to-client**.

![](images/Pasted%20image%2020261111182731.png)

Отфильтруем пакеты по ip публичного сервера:

```wireshark
ip.addr == 203.0.113.10
```

###### Allocate Request

![](images/Pasted%20image%2020261111182959.png)

Видно, что первый запрос был `Allocate Request`. По сути это протокол STUN, но с классов `Request` и методом `Allocate`.

`REQUESTED-TRANSPORT`: UDP Указывает транспортный протокол, который TURN-сервер должен использовать для выделяемого ретрансляционного порта (в данном случае запрашивается протокол UDP).

`LIFETIME 777` Задает желаемое время жизни (в секундах) для выделенного соединения и порта на сервере. Если клиент не обновит запрос в течение 777 секунд, сервер освободит эти ресурсы.

`EVEN-PORT` Требует от сервера выделить четный номер порта для ретрансляции. Это часто нужно протоколу RTP (для передачи аудио и видео), где сам медиапоток идет по четному порту, а сопутствующий протокол управления RTCP использует следующий за ним нечетный порт.

`FINGERPRINT` Содержит контрольную сумму (CRC-32) всего пакета. Этот атрибут помогает получателю быстро отличить сообщения протокола STUN/TURN от пакетов других протоколов (например, RTP или DTLS), которые могут передаваться через тот же самый сетевой порт.

###### Allocate Error Response

![](images/Pasted%20image%2020261113145028.png)

В ответ пришел пакет с типом сообщения `Allocate Error Response`, которое говорит, что cервер отклонил первоначальный запрос. 

В атрибутах можно заметить `ERROR-CODE 401 (Unauthenticated)`, которая говорит, почему сервер отклонил первоначальный запрос. Это произошло из-за того, что сервер не авторизовался на сервере, то есть первый запрос был без учетных данных. 

`NONCE: ea0d5ec5b43599f0` Уникальная случайная строка символов, сгенерированная сервером для защиты от атак повторного воспроизведения. Клиент должен включить это значение в свой следующий запрос при вычислении хеша пароля.

`REALM: testturnserver` Имя области аутентификации (домена безопасности) на сервере. Оно подсказывает клиенту, какую именно пару логина и пароля нужно использовать для доступа к этому серверу.

###### Allocate Request

![](images/Pasted%20image%2020261113145641.png)

Клиент снова отправляет запрос на выделение ретранслируемого адреса на TURN сервере.
Но в отличии от первого запроса, появились такие атрибуты, как 
- `USERNAME`: имя учетной записи клиента, от лица которой запрашивается выделение ретрансляционного порта на сервере.
- `NONCE`: одноразовый криптографический токен, который сервер прислал в предыдущем пакете. Возвращая его обратно, клиент доказывает, что запрос свежий и не перехвачен злоумышленником ранее.
- `MESSAGE_INTEGRITY`: криптографическая подпись пакета (HMAC-SHA1). Она вычисляется на основе содержимого всего сообщения и секретного ключа, который формируется из **USERNAME**, **REALM** и **пароля пользователя**. Этот атрибут позволяет серверу проверить подлинность клиента (не передавая сам пароль по сети в открытом виде) и убедиться, что пакет не был изменен при передаче.

###### Allocate Success Response

![](images/Pasted%20image%2020261113150739.png)

В ответе мы можем заметить, что сервер прислал успешный ответ с выделенным адресом. 

`XOR-RELAYED-ADDRESS: 203.0.113.10:49080`: это публичный IP-адрес и четный порт на TURN-сервере, которые выделены специально для этого клиента. Префикс XOR означает, что адрес замаскирован, чтобы промежуточные NAT-маршрутизаторы не испортили его при глубокой проверке пакетов.

`XOR-MAPPED-ADDRESS: 203.0.113.1:60737`: Внешний публичный IP-адрес и порт самого клиента, какими их увидел TURN-сервер после прохождения клиентского NAT. Эта информация позволяет клиенту узнать свой публичный адрес в интернете (как при обычном STUN-запросе).

`RESERVATION-TOKEN` Специальный токен резервирования, который сервер возвращает в ответ на атрибут **EVEN-PORT** из запроса. Сервер зарезервировал следующий нечетный порт (`49081`), и клиент сможет забрать его отдельным запросом, предъявив этот токен.

Далее клиент запросит еще один адрес с нового порта и воспользуется `RESERVATION-TOKEN`, чтобы получить зарезервированный порт:

![](images/Pasted%20image%2020261113152721.png)

###### Refresh Request

![](images/Pasted%20image%2020261113151505.png)

Клиент отправляет этот запрос, чтобы продлить время жизни ранее выделенного ретрансляционного адреса и порта на TURN-сервере.

###### Refresh Responce

![](images/Pasted%20image%2020261113151642.png)

Это ответ TURN-сервера, который подтверждает, что таймер жизни выделенного порта успешно обновлен.

###### Channel-Bind Request

![](images/Pasted%20image%2020261113152153.png)

Клиент отправляет этот запрос, чтобы привязать короткий 2-байтовый номер канала к конкретному IP-адресу и порту собеседника (пира). Это позволяет в дальнейшем пересылать данные с минимальными накладными расходами (используя компактные сообщения _ChannelData_ вместо громоздких заголовков _Send/Data_). Кроме того, привязка канала автоматически создает разрешение на прием трафика от этого собеседника.

`CHANNEL-NUMBER: 0x5e39`: указывает номер канала, который клиент хочет закрепить за собеседником. В дальнейшем все пакеты для этого адреса будут маркироваться именно этим коротким номером.

`XOR-PEER-ADDRESS: 203.0.113.10:49081`: ip адрес и порт собеседника, с которым устанавливается обмен данными через TURN-сервер. Как и другие адреса в STUN/TURN, он замаскирован с помощью операции XOR для защиты от искажения промежуточными NAT-маршрутизаторами.

###### Channel-Bind Success Responce 

![](images/Pasted%20image%2020261113153007.png)

Это ответ TURN-сервера на запрос привязки канала (пакет № 36), который подтверждает, что номер канала успешно закреплен за адресом собеседникa.

###### CreatePermission Request

![](images/Pasted%20image%2020261113153550.png)

Этот запрос клиент отправляет для того, чтобы TURN-сервер разрешил прием и пересылку входящих пакетов от конкретного внешнего адреса.

`XOR-PEER-ADDRESS: 203.0.113.10:49081`: указывает IP-адрес (и порт) собеседника, которому разрешается отправлять данные через выделенный порт на TURN-сервере.

###### CreatePermission Success Response

![](images/Pasted%20image%2020261113153733.png)

Это подтверждение от TURN-сервера о том, что правило фильтрации создано и теперь сервер будет принимать и пересылать клиенту трафик от указанного собеседника.

###### TURN ChannelData Message

![](images/Pasted%20image%2020261113153859.png)

Это уже непосредственная передача полезных данных собеседнику через привязанный ранее канал.

`Channel Number: 0x5147` Двухбайтовый идентификатор канала, который клиент привязал к конкретному собеседнику

`Data (100 bytes)`: сама полезная нагрузка (например, медиапакет RTP с аудио или видео), которую TURN-сервер распакует из заголовка ChannelData и отправит в чистом виде по UDP на адрес собеседника.

#### Overview Diagrams
##### Фаза 1: Allocation on the TURN server

На этом этапе оба участника (Peer A и Peer B) независимо друг от друга обращаются к TURN-серверу, чтобы арендовать на нем публичный IP-адрес и порт для ретрансляции трафика. 

1. Сначала каждый клиент отправляет запрос **Allocate Request** без учетных данных, так как у него еще нет актуального токена безопасности.
2. Сервер отклоняет запрос с ошибкой **401 Unauthorized** и передает область аутентификации (**REALM**) вместе с одноразовым токеном (**NONCE**).
3. Клиенты повторно отправляют **Allocate Request**, добавив имя пользователя (**USERNAME**) и криптографическую подпись (**MESSAGE-INTEGRITY**), вычисленную на основе пароля и полученного токена.
4. После успешной проверки сервер выделяет каждому участнику свой внешний ретрансляционный порт (**49080** для Peer A и **55120** для Peer B).

```mermaid
sequenceDiagram
    autonumber
    participant A as Peer A<br/>(192.168.1.10 | 203.0.113.1)
    participant T as TURN Server<br/>(203.0.113.10)
    participant B as Peer B<br/>(192.168.1.10 | 203.0.113.2)

    par Peer A
        A->>T: Allocate Request (no credentials)
        T-->>A: 401 Unauthorized + REALM + NONCE
        A->>T: Allocate Request (USERNAME + MESSAGE-INTEGRITY)
        T-->>A: Allocate Success (relayed port 49080)
    and Peer B
        B->>T: Allocate Request (no credentials)
        T-->>B: 401 Unauthorized + REALM + NONCE
        B->>T: Allocate Request (USERNAME + MESSAGE-INTEGRITY)
        T-->>B: Allocate Success (relayed port 55120)
    end
```

##### Фаза 2:  Address exchange via the signaling server

TURN-сервер ничего не знает о том, кто с кем хочет связаться, поэтому участники обмениваются своими выделенными ретрансляционными адресами через отдельный **сигнальный сервер**.

1. **Peer A** формирует приглашение на сеанс (**SDP Offer**), указывая в нем свой арендованный адрес на TURN-сервере (`203.0.113.10:49080`), и отправляет его через сигнальный сервер.
2. **Peer B** получает это приглашение, принимает звонок и отправляет в ответ свой **SDP Answer**, в котором сообщает собственный ретрансляционный адрес (`203.0.113.10:55120`).
3. После завершения обмена оба собеседника знают, на какой именно порт TURN-сервера нужно отправлять пакеты.


```mermaid
sequenceDiagram
    autonumber
    participant A as Peer A<br/>(192.168.1.10 | 203.0.113.1)
    participant S as Signaling Server<br/>(SIP / WebSocket)
    participant B as Peer B<br/>(192.168.1.10 | 203.0.113.2)

    A->>S: SDP Offer (relay candidate 203.0.113.10:49080)
    S->>B: Forward SDP Offer
    B->>S: SDP Answer (relay candidate 203.0.113.10:55120)
    S->>A: Forward SDP Answer
    Note over A,B: A learns about port 55120, B learns about port 49080
```

##### Фаза 3: Permissions and channel binding

Ради безопасности по умолчанию TURN-сервер блокирует весь входящий трафик на выделенные порты. Перед началом разговора каждый участник должен открыть доступ для собеседника и настроить быстрый канал передачи.

1. **Создание разрешения (CreatePermission):** Каждый участник сообщает серверу IP-адрес собеседника, с которого разрешено принимать пакеты (в данном случае оба указывают IP-адрес ретранслятора `203.0.113.10`).
2. **Привязка канала (ChannelBind):** Чтобы не пересылать в каждом пакете длинные STUN-заголовки с полным IP-адресом и портом получателя, участники закрепляют за адресом собеседника короткий 2-байтовый идентификатор канала (**0x4000** у Peer A и **0x4001** у Peer B).


```mermaid
sequenceDiagram
    autonumber
    participant A as Peer A<br/>(192.168.1.10 | 203.0.113.1)
    participant T as TURN Server<br/>(203.0.113.10)
    participant B as Peer B<br/>(192.168.1.10 | 203.0.113.2)

    par Peer A
        A->>T: CreatePermission (allow 203.0.113.10)
        T-->>A: Success
        A->>T: ChannelBind (0x4000 <-> 203.0.113.10:55120)
        T-->>A: Success
    and Peer B
        B->>T: CreatePermission (allow 203.0.113.10)
        T-->>B: Success
        B->>T: ChannelBind (0x4001 <-> 203.0.113.10:49080)
        T-->>B: Success
    end
```

##### Фаза 4: Media exchange

На этом этапе начинается двусторонний обмен голосом или видео в реальном времени с использованием компактных сообщений **ChannelData** (всего 4 байта служебного заголовка вместо полноценного STUN-пакета).

1. **Передача от A к B:** Peer A упаковывает аудиопакет в **ChannelData** с номером канала **0x4000** и отправляет на сервер. TURN-сервер перенаправляет данные внутри себя с порта **49080** на порт **55120**, переупаковывает их в канал **0x4001** и доставляет Peer B.
2. **Передача от B к A:** Обратный поток идет зеркально - Peer B шлет данные в канал **0x4001**, сервер перекладывает их с порта **55120** на порт **49080** и отправляет Peer A с меткой канала **0x4000**.


```mermaid
sequenceDiagram
    autonumber
    participant A as Peer A<br/>(192.168.1.10 | 203.0.113.1)
    participant T as TURN Server<br/>(203.0.113.10)
    participant B as Peer B<br/>(192.168.1.10 | 203.0.113.2)

    A->>T: ChannelData (0x4000 + audio)
    T->>T: Relay inside server (port 49080 → 55120)
    T->>B: ChannelData (0x4001 + audio)

    B->>T: ChannelData (0x4001 + audio)
    T->>T: Relay inside server (port 55120 → 49080)
    T->>A: ChannelData (0x4000 + audio)
```

##### Фаза 5: Keep-alive и teardown

Аренда портов и привязка каналов на TURN-сервере имеют ограниченный срок действия, чтобы не занимать ресурсы сервера при обрыве связи.

1. **Поддержание сессии (Keep-alive):** Пока идет разговор, клиенты периодически отправляют запросы **Refresh Request** (указывая время жизни **LIFETIME = 777** секунд), чтобы сбросить таймер и продлить аренду порта.
2. **Завершение вызова (Teardown):** Когда один из участников завершает звонок, по сигнальному серверу передается команда отбоя (**Hang-up signal**). После этого оба клиента отправляют финальный запрос **Refresh Request со значением LIFETIME = 0**, заставляя TURN-сервер немедленно закрыть выделенные порты (**49080** и **55120**) и очистить правила фильтрации.


```mermaid
sequenceDiagram
    autonumber
    participant A as Peer A<br/>(192.168.1.10 | 203.0.113.1)
    participant T as TURN Server<br/>(203.0.113.10)
    participant S as Signaling Server<br/>(SIP / WebSocket)
    participant B as Peer B<br/>(192.168.1.10 | 203.0.113.2)

    A->>T: Refresh Request (LIFETIME = 777)
    T-->>A: Refresh Success (LIFETIME = 777)

    A->>S: Hang-up signal
    S->>B: Hang-up signal

    par Peer A
        A->>T: Refresh Request (LIFETIME = 0)
        T-->>A: Success (port 49080 released)
    and Peer B
        B->>T: Refresh Request (LIFETIME = 0)
        T-->>B: Success (port 55120 released)
    end
```

### NAT filtering и mapping

Чтобы в будущем нам определить, какие настройки возможны у разных 

По **RFC 4787** есть **3 типа mapping** и **3 типа filtering**, всего **9 комбинаций**.

**Mapping (как выбирается внешний ip:port для внутреннего ip:port):**
- **EIM (Endpoint-Independent)**: один внешний ip:port для любого получателя.
- **ADM (Address-Dependent)**: новый внешний порт для каждого IP получателя.
- **APDM (Address-and-Port-Dependent)**: новый внешний порт для каждой пары IP:порт получателя.
**Filtering (кому разрешено слать пакеты на этот внешний ip:port):**
- **EIF (Endpoint-Independent)**: кому угодно.
- **ADF (Address-Dependent)**: только IP, которым внутренний хост уже отправлял пакеты.
- **APDF (Address-and-Port-Dependent)**: только ip:port, которым хост уже отправлял пакеты.

**Вопрос:** если Mapping отвечает только за то, как выделаются порты, а filtering за то, можно ли пропускать пакеты, то при слабом filtering возможно ли отправить пакет с другого ip и port при ADM или APDM? 

Добавим на **PublicHost** второй публичный адрес. Для этого сначала узнаем название интерфейса. В моем случае это `ens33`:

![](images/Pasted%20image%2020261117193945.png)

В настройках сети добавляем статический статический ip адрес `203.0.113.11`:

```bash
sudo ip address add 203.0.113.11/24 dev ens33
```

![](images/Pasted%20image%2020261117194138.png)

В `coturn` сервере добавляем дополнительный ip и альтернативный порт. Для этого открываем файл конфигурации `/etc/turnserver.conf` и добавляем следующие значения:

```conf
listening-ip=203.0.113.11
alt-listening-port=3479

rfc5780
```

![](images/Pasted%20image%2020261117193303.png)

После удаляем или комментируем строку `no-rfc5780`:

![290](images/Pasted%20image%2020261117194537.png)

Сохраняем конфигурацию и перезапускаем службу:

```bash
sudo systemctl restart coturn
```

![](images/Pasted%20image%2020261117192920.png)

Чтобы понять, какой перед нами тип NAT, можно провести тест: 
1) C хоста отправляем stun запрос на внешний сервер на первый ip и первый порт. 
2) Получаем stun ответ (ответ 1).
3) В этой же сессии отправляем stun запрос на второй внешний ip сервера, но на тот же порт.
4) Получаем stun ответ (ответ 2).  
5) Если **ответ 1** отличается от **ответ 2**, то продолжаем:
6) В этой же сессии отправляем stun запрос на второй ip и второй порт внешнего сервера.
7) Получаем stun ответ (ответ 3).  
8) Сравниваем результаты.

Если 
- Ответ 1 = Ответ 2, это EIM
- Ответ 1 != Ответ 2, но Ответ 2 = Ответ 3, это ADM
- Ответ 1 != Ответ 2 и Ответ 2 != Ответ 3, это APDM

(Ссылка: https://www.rfc-editor.org/info/rfc5780/?utm_source=chatgpt.com#section-4.3)


Чтобы понять, какой перед нами тип Filtering, можно провести тест:
1) С хоста отправляем STUN запрос на первый IP внешнего сервера.
2) Получаем STUN-ответ с основного IP и порта (ответ 1).
3) В этой же сессии отправляем STUN-запрос на первый IP, но просим сервер ответить с другого IP и другого порта.
4) Смотрим, пришел ли ответ (ответ 2). Если пришел, значит у нас EIF (пропускает всех). Если нет, продолжаем. 
5) В этой же сессии отправляем STUN запрос на первый IP, но просим сервер ответить с того же IP, но с другого порта.
6) Смотрим, пришел ли ответ (ответ 3).

Если:
 - Пришел ответ 3, значит это ADF (пускает только со знакомого IP, порт не важен).
 - Не пришел ни ответ 2, ни ответ 3, значит это APDF (пускает только со знакомого IP и знакомого порта).

(Ссылка: https://www.rfc-editor.org/info/rfc5780/?utm_source=chatgpt.com#section-4.4)

Чтобы определить текущий **mapping** и **filtering** можно воспользоваться утилитой из пакета `coturn`, которая называется `turnutils_natdiscovery`. 
Выше мы настроили уже необходимую конфигурацию для `coturn`, поэтому сразу перейдем к **Host1**. 

На **Host1** запускаем `turnutils_natdiscovery -m -p 3478 203.0.113.10`. Флаг `-m` говорит о том, что мы запускаем утилиту для выявления типа **mapping**:

![](images/Pasted%20image%2020261117202705.png)

Теперь на **Host1** запускаем `turnutils_natdiscovery -f -p 3478 203.0.113.10`. Флаг `-f` говорит о том, что мы запускаем утилиту для выявления типа **filtering**.

![](images/Pasted%20image%2020261117202909.png)

После тестов видно, что нам MicroTik настроен следующим образом:
- **Mapping**: EIM
- **Filtering**: APDF

### Немного о планах

##### Часть 1: что мы измеряем?

###### Измерение 1: Класс NAT. 

То есть это пара Mapping и Filtering. 
- **Mapping**: мы шлем пакеты с одного локального порта на разные адреса сервера. Смотрим, какой внешний **ip:порт** видит сервер.
	- Всегда один и тот же: **EIM**
	- Меняется при смене IP назначения: **ADM**
	- Меняется при смене порта назначения: **APDM**
- **Filtering**: открываем дыру к серверу. Потом просим сервер ответить с другого адреса.
	- Ответ с другого IP и другого порта дошёл: **EIF**
	- Дошёл только ответ с того же IP, но с другого порта: **ADF**
	- Не дошёл ни тот ни другой: **APDF**

Это те же тесты, что внутри `turnutils_natdiscovery`. Но для надежности лучше использовать 3 источника, а не один. Например:
- `turnutils_natdiscovery`
- Собственный скрипт, например, на Python.
- `tcpdump` на сервере. Он показывает, с какого внешнего порта пришёл пакет и какие ответы реально ушли.

Результат считается принятым, если все три источника дали одинаковый результат.

###### Измерение 2: успех hole punching для пары классов. 

Для каждой пары отвечаем на вопрос: "установилось ли прямое UDP-соединение, да или нет, и в скольких прогонах"

##### Часть 2: Правила эксперимента

Для каждого класса (пара mapping и filtering) ставим один из трех статусов:
1) **изначальное**: есть готовая опция
2) **составное**: собрано вручную из правил
3) **невозможно**: не получилось получить класс

**Две модели клиента для punching** 
- **Простой**: клиент шлёт пакеты строго на адрес, который сообщил партнёр.
- **ICE-подобный**: клиент принимает пакет с любого адреса и дальше отвечает на адрес отправителя.

**Критерий успеха** 
Обе стороны получили пробу от партнёра в течение 10 секунд. Пробы идут каждые 200 мс с nonce и меткой времени.

##### Часть 3: результат MicroTik (Заполняется по мере тестирования)

| №   | Целевой класс      | Конфигурация         | natdiscovery                                  | свой скрипт                                   | tcpdump (сервер)                              | Статус                 | Комментарий                                                                                                                                                                                                                      |
| --- | ------------------ | -------------------- | --------------------------------------------- | --------------------------------------------- | --------------------------------------------- | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | EIM + APDF         | `masquerade`, дефолт | EIM + APDF                                    | EIM + APDF                                    | EIM + APDF                                    | изначальное            | -                                                                                                                                                                                                                                |
| 2   | EIM + EIF          | ниже EIN правила     | EIM + EIF                                     | EIM + EIF                                     | EIM + EIF                                     | изначальное            | Динамический EIF, только для UDP. EIF появляется только при наличии **обоих** EIN-правил: без srcnat EIN или без dstnat EIN результат EIM + APDF. Правило `forward accept connection-nat-state=ein-dnat` на результат не влияет. |
| 3   | EIM + ADF (точный) | невозможно           | EIM + EIF (смотреть по отдельности EIM + ADF) | EIM + EIF (смотреть по отдельности EIM + ADF) | EIM + EIF (смотреть по отдельности EIM + ADF) | составное (невозможно) | можно реализовать только `IP -> IP`, а не `IP:port -> IP`                                                                                                                                                                        |
| 4   | ADM + EIF          |                      |                                               |                                               |                                               |                        |                                                                                                                                                                                                                                  |
| 5   | ADM + ADF          |                      |                                               |                                               |                                               |                        |                                                                                                                                                                                                                                  |
| 6   | ADM + APDF         |                      | APM + APDF                                    | APM + APDF                                    | APM + APDF                                    | изначальное            | статично указываем порты к каждому ip. Работает только с одной сессией за раз. При нескольких подключениях или мгновенных последовательных подключениях выдает timeout.                                                          |
| 7   | APDM + EIF         |                      |                                               |                                               |                                               |                        |                                                                                                                                                                                                                                  |
| 8   | APDM + ADF         |                      |                                               |                                               |                                               |                        |                                                                                                                                                                                                                                  |
| 9   | APDM + APDF        | правила ниже         | APDM + APDF                                   | APDM + APDF                                   | APDM + APDF                                   | составное              | Иногда выдает поведение `EIM` или `ADM`. Но при увеличении правил `masquarade` поведение остается `APDM`. В моем случае при 15 правилах наблюдалось только поведение `APDM`                                                      |

### MicroTik. Определяем, какие типы NAT может выдать

### Default 

Сначала экспортируем наши настройки в MicroTik:

```MicroTik
ip firewall nat export
```

![](images/Pasted%20image%2020261125161459.png)

```MicroTik
ip firewall filter export
```

![](images/Pasted%20image%2020261125161601.png)

```
ip firewall connection tracking print
```

![](images/Pasted%20image%2020261125161722.png)

Тут запоминаем поля `udp-timeout` и `udp-stream-timeout`. В моем случае они `30s` и `3m` соответственно.

##### Turnutils_natdiscovery

На **Host1** запускаем утилиту `turnutils_natdiscovery`, чтобы выяснить текущий тип NAT. 

```bash
turnutils_natdiscovery -f -m 203.0.113.10
```

![](images/Pasted%20image%2020261125162650.png)

После тестов видно, что нам MicroTik настроен следующим образом:
- **Mapping**: EIM
- **Filtering**: APDF

##### Свой скрипт и tcdump

Запускаем `tcpdump` на сервере, роутере и на хосте за NAT:

```bash
// PublicHost
sudo tcpdump -ni ens33 -w default_microtik_test1.pcap udp and \( port 3478 or port 3479 \)
``` 

![](images/Pasted%20image%2020261127160045.png)

После этого запускаем скрипт:

```bash
python3 ./owntest.py 203.0.113.10
```

![](images/Pasted%20image%2020261127160334.png)

Видим, что результат `EIM + APDF`.
Теперь проанализируем траффик с `tcpdump`:

![](images/Pasted%20image%2020261127162811.png)

Мы видим, что первые 4 пары были направлены на выявления типа mapping. А последующие, оставшиеся без ответа, на выявление типа filtering. 

###### Фаза 1: Mapping (строки 1-8, порт 53527)

| Строки | Запрос на | Ответ пришёл | `XOR-MAPPED-ADDRESS` |
| ------ | --------- | ------------ | -------------------- |
| 1-2    | IP1:3478  | IP1:3478     | `203.0.113.1:53527`  |
| 3-4    | IP2:3478  | IP2:3478     | `203.0.113.1:53527`  |
| 5-6    | IP2:3479  | IP2:3479     | `203.0.113.1:53527`  |
| 7-8    | IP1:3479  | IP1:3479     | `203.0.113.1:53527`  |

Во всех четырёх случаях внешний порт один и тот же (`53527`), хотя адресат менялся и по IP, и по порту. Значит, **EIM**.

###### Фаза 2: Filtering (строки 9-22, порт 44947)

| Строки | Время  | Что отправил клиент           | Откуда ответил сервер |
| ------ | ------ | ----------------------------- | --------------------- |
| 9-10   | 0.0045 | обычный запрос на IP1:3478    | IP1:3478              |
| 11-12  | 0.0051 | `Change IP and Port`          | **IP2:3479**          |
| 13-14  | 1.0076 | `Change IP and Port` (повтор) | IP2:3479              |
| 15-16  | 2.0091 | `Change IP and Port` (повтор) | IP2:3479              |
| 17-18  | 3.0099 | `Change Port`                 | **IP1:3479**          |
| 19-20  | 4.0105 | `Change Port` (повтор)        | IP1:3479              |
| 21-22  | 5.0117 | `Change Port` (повтор)        | IP1:3479              |

Дамп сервера показывает только то, что сервер отправил. Но интервалы повторов ровно по 1 секунде и по 3 повтора на каждый тип запроса означают, что скрипт не получил ответ и повторил запрос (в request() таймаут 1 секунда и 3 попытки). Если бы ответ дошёл, повторов не было бы.

Итог:
`EIM + APDF`, то есть совпадает с `turnutils_natdiscovery` и выводом нашего скрипта. 

### EIM + EIF

Попробуем создать `EIM + EIF` на MicroTik. 
По сути это поведение, когда внешний адрес и порт не зависят от адреса и порта, к которым мы подключаемся, а правила фильтрации пропускают любые адреса. 

Сначала отключаем предыдущую настройку NAT:

```MicroTik
ip firewall nat print
ip firewall nat disable 0
ip firewall nat print
```

![](images/Pasted%20image%2020261129151126.png)

После этого удаляем текущие соединения (если есть): 

```MicroTik
ip firewall connection remove [find]
```


После этого проверяем, что nat действительно не работает. Для этого с **Host1** пингуем внешний адрес, например, `203.0.113.10`:

![](images/Pasted%20image%2020261129151903.png)

Теперь настроим новые настройки nat. 

```MicroTik
/ip firewall nat
add action=endpoint-independent-nat chain=srcnat out-interface=ether2 protocol=udp randomise-ports=no comment="EIM + EIF"
add action=endpoint-independent-nat chain=dstnat in-interface=ether2 protocol=udp randomise-ports=no comment="EIM + EIF"
```

Во время проверки роботоспобосности, стало ясно, что пинг не проходит:

![](images/Pasted%20image%2020261129152832.png)

После мониторинга траффика ъ становиться ясно, что маршрутизатор не подменяет ip.
Ниже предоставлен дамп с **PublicHost**:

![](images/Pasted%20image%2020261129153822.png)

Подмена не происходит, так как правило `masquerade` мы отключили. Наше правило, которое мы добавили выше работает только для udp. То есть, если запустить нашу утилиту для проверки типа mapping и filtering, то она сработает и выведет результат:

![](images/Pasted%20image%2020261129155406.png)

То есть конечная реализация будет выглядеть следующим образом:

```MicroTik
/ip firewall nat add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=srcnat action=masquarade randomise-ports=no out-interface=ether2
```

![](images/Pasted%20image%2020261129155715.png)

Как можно заметить, появилось правило `place-before`, которое ставит правила выше остальных. Это необходимо, чтобы старые правила не перекрывали старые.
Конечно, в моем случае я все сначала удалил, так что мне нет необходимости указывать данный аргумент, но все же лучше указать. 

Так же нам надо добавить правило `masquarade`. 

```
/ip firewall filter add chain=forward action=accept connection-nat-state=ein-dnat in-interface=ether2
```

![](images/Pasted%20image%2020261129155735.png)

Теперь `ping` проходит:

![](images/Pasted%20image%2020261129155810.png)

Проверим тип nat:

1) Python код:

![](images/Pasted%20image%2020261129155958.png)

Вывод: `EIM + EIF`

2) Dump:

![](images/Pasted%20image%2020261129160055.png)

Видно, что для `mapping` внешний адрес был один

![](images/Pasted%20image%2020261129160859.png)

Для `filtering`:

![](images/Pasted%20image%2020261129160916.png)

Вывод: `EIM + EIF`

3) `turnutils_natdiscovery`

![](images/Pasted%20image%2020261129161046.png)

Вывод: `EIM + EIF`

Все три результата показали `EIM + EIF`, но это работает только для UDP. Полная конфигурация:

```MicroTik
/ip firewall nat add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=srcnat action=masquarade randomise-ports=no out-interface=ether2

/ip firewall filter add chain=forward action=accept connection-nat-state=ein-dnat in-interface=ether2
```

Также, я после поигрался с настройками srcnat и dstnat и filtering и пришел к следующему выводу: 

| srcnat (EIN) | dstnat (EIN) | masquerade | filter (forward accept) | Результат  |
| ------------ | ------------ | ---------- | ----------------------- | ---------- |
| да           | да           | да         | да                      | EIM + EIF  |
| да           | да           | да         | нет                     | EIM + EIF  |
| нет          | да           | да         | да                      | EIM + APDF |
| да           | нет          | да         | да                      | EIM + APDF |

### EIM + ADF (???)

Попробуем настроить `EIM + ADF`.

Для этого воспользуемся настройкой `EIM + EIF`, а дальше поверх наложим правила фильтрации и посмотрим, даст ли это ожидаемый результат. 

```MicroTik
/ip firewall nat add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 randomise-ports=no place-before=0

/ip firewall nat add chain=srcnat action=masquarade out-interface=ether2
```

Далее для более простой работы, я буду использовать программу WinBox, которая предоставляет настройки MicroTik в графической оболочке. 

Загружаем для нашей машины Winbox с офицального сайта:
https://mikrotik.com/download/winbox

В моем случае я установил WinBox на **Host1**.

Открываем программу и подключаемся к роутеру. Я подключаюсь по MAC адресу, чтобы при модификации ip адресов, содеинениее не слетело.

![](images/Pasted%20image%2020261130151319.png)

Логин и пароль остаются от MicroTik.

Во вкладке `ip -> firewall -> nat` можно увидеть наши настройки nat.

![](images/Pasted%20image%2020261130151452.png)

Правило фильтрации ADF говорит, что нельзя получить пакет от адреса, с которым ранее мы не инициализировали связь.

Добавим правило маркировки. То есть все пакеты, которые вышли из внутренней сети, будут попадать в таблицу. Для этого во вкладке Merge: 

- **General -> Chain:** prerouting
- **General -> in-interface:** ether1
- **Action -> Action:** add-dst-to-address-list
- **Action -> Adress List**: contacted (Любое название)
- **Action -> Timeout:** 00:01:00 (1 минута)

![](images/Pasted%20image%2020261130154540.png)

![](images/Pasted%20image%2020261130155042.png)

Теперь, если, например, с **Host1** пропинговать **PublicHost**, то можем заметить, что в таблице появляется ip адрес:

![](images/Pasted%20image%2020261130155518.png)

После этого зайдем в `nat -> dstnat` и отредактируем поле `src address list`, вписав туда `contracted`. 

![](images/Pasted%20image%2020261130174150.png)

Во время тестов, python код и утилита `turnutlis_natdiscovery -f -m` выдали `EIM + EIF`:

![](images/Pasted%20image%2020261130174350.png)

![](images/Pasted%20image%2020261130174525.png)

Я перепробовал еще много результатов, но иного вывода не получил. Когда я решил проанализировать пакеты и выяснить причину, я пришел к выводу, что проблема заключается в том, что таблица `contracted` в MicroTik, которую мы создали, содержит только ip адреса, а значит запись формируется по `IP -> IP`, а не `IP:port -> IP`. 

Это отчетливо видно, если проанализировать пакеты:

![](images/Pasted%20image%2020261130174802.png)

Видно, что на этапе определения типа mapping, мы уже обращаемся к адресу `203.0.113.11`, что создает запись в таблице. Из-за этого при определении типа `filtering`, пакеты пропускаются MicroTik. 

Для подтверждения гипотезы можно провести тест: определить только тип filtering без предыдущей инициализации с помощью mapping. 
Например, воспользуемся утилитой `turnutils_natdiscovery`:

![](images/Pasted%20image%2020261130175113.png)

Можно заметить, что тип `filtering` получился `ADF`.

### ADM

Сначала настроим `EIM + EIF`:

![](images/Pasted%20image%2020261202152136.png)

После этого нам нужно придумать, как сделать так, чтобы порты были разные только для разных ip адресов.

Самым простым решением кажется просто включить рандомизацию портов в настройках `srcnat (ein)` и `dstnat (ein)`:

![](images/Pasted%20image%2020261202152256.png)

Проверяем:

![](images/Pasted%20image%2020261202152417.png)

После множества попыток составить ADM, я пришел к выводу, что единственный вариант, найденный мной, это статическое назначение портов на адреса. Например:

- **public ip:** 203.0.113.10, **port**: 50000
- **public ip:** 203.0.113.11, **port**: 50001
- **public ip:** 203.0.113.2, **port**: 50002

Для этого добавляем 3 правила `masquarade`:


| Rule | chain  | src.address  | dst. address | action     | port  |
| ---- | ------ | ------------ | ------------ | ---------- | ----- |
| 1    | srcnat | 192.168.1.10 | 203.0.113.10 | masquerade | 50000 |
| 2    | srcnat | 192.168.1.10 | 203.0.113.11 | masquerade | 50001 |

![](images/Pasted%20image%2020261202163230.png)

Также функция `to-ports` работает только для определенных протоколов:

![](images/Pasted%20image%2020261202162850.png)

В моем случае я выбрал только `udp`, чтобы сократить кол-во правил. 

![](images/Pasted%20image%2020261202163145.png)

Мы получили ADM, но проблема в том, что первое соединение не дает работать последующим:

![](images/Pasted%20image%2020261202164213.png)

Попробуем использовать `src-nat`:

![](images/Pasted%20image%2020261202163753.png)

Проблема остается та же. 

![](images/Pasted%20image%2020261202165505.png)

Отдельно тест выдает `APDF`:

![](images/Pasted%20image%2020261202165603.png)

То же самое можно сказать и с нашим кодом:
Один запуск выдает ошибку:

![](images/Pasted%20image%2020261202170054.png)

По отдельности выдает `ADM + APDF`:

![](images/Pasted%20image%2020261202170011.png)

Поскольку в правилах жёстко указан **один конкретный порт** (`50000` и `50001`), эта конфигурация идеально работает для **одного исходящего сокета в единицу времени**. Если одновременно открыть два разных локальных сокета к `203.0.113.10`, второй сокет не сможет занять уже используемый порт `50000` и пакет отбросится.

Таким образом считаю, что можно сказать, что ADF нельзя сделать в MicroTik.


### APDM + APDF

Для того, чтобы настроить APDM, мы создадим несколько правил `masquarade`, где каждое правило будет привязывать соединение к конкретному диапазону портов. 

Для этого перейдем во вкладку NAT и создадим 5 правил `masquarade`:

Для всех выбираем:
- **Chain:** srcnat
- **Protocol**: udp
- **Out. interface:** ether2 
- **Action:** masquerade

| ID  | Per Connection Classifier       | To Ports    |
| --- | ------------------------------- | ----------- |
| 1   | both addresses and port : 5 / 0 | 0-13107     |
| 2   | both addresses and port : 5 / 1 | 13108-26214 |
| 3   | both addresses and port : 5 / 2 | 26215-39321 |
| 4   | both addresses and port : 5 / 3 | 39322-52428 |
| 5   | both addresses and port : 5 / 4 | 52429-65535 |

![](images/Pasted%20image%2020261203162954.png)

Таким образом получается 5 правил:

![](images/Pasted%20image%2020261203162930.png)

Проведем тест:

1) `turnutils_natdiscovery`:

![](images/Pasted%20image%2020261203163147.png)

Вывод: `APDM + APDF`

2) Python код:

![](images/Pasted%20image%2020261203163327.png)

3) Wireshark:

Для каждой новой пары ip:port выдается новый внешний порт, что соответствует  поведению `Address and Port Dependent Mapping`:

![](images/Pasted%20image%2020261203163457.png)

Для **filtering** можно заметить, что пользователь так и не получил ответ, что говорит об поведении `APDF`, который и так используется в `masquarade`:

![](images/Pasted%20image%2020261203164325.png)

Вывод: `APDM + APDF`

Также замечет артефакт, что иногда выдает поведение `ADM` или `EIM`, а не `APDF`:

Python test: 

![](images/Pasted%20image%2020261203164541.png)

turnutils_natdiscovery:

![](images/Pasted%20image%2020261203164805.png)

Это происходит из-за того, что новые соединения попадают в тот же диапазон портов, что и раньше, а в логике MicroTik стоит правило: сохранять порт при возможности. Чтобы это исправить, можно добавить больше правил `masquarade`, например, в моем случае я увеличил деление до 15 правил:

![](images/Pasted%20image%2020261203170945.png)

После этого проблем не наблюдалось. 

![](images/Pasted%20image%2020261203170931.png)

### ADM + APDF Version 2

попробуем натсроить такое повделение снова, только в этот раз с `per-connection-classifier`: 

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

Проверяем: 

Отдельно `filtering`:

![](images/Pasted%20image%2020261207150057.png)

Вывод: `APDF`

Отдельно `mapping`:

![](images/Pasted%20image%2020261207150401.png)

Вывод: `ADM`

Три теста:

1) `turnutils`:

![](images/Pasted%20image%2020261207150456.png)

Вывод: `ADM + APDF`

2) Python test:

![](images/Pasted%20image%2020261207150620.png)

3) Wireshark

Видно, что при определении типа `mapping`, адрес `203.0.113.10` получил порт `4997`, а адрес `203.0.113.11` получил порт `62729`, что соответствует поведению `ADM`.

![](images/Pasted%20image%2020261207151116.png)

При определении `filtering`, **Host1** так и не получил ответ от другого адреса и порта, что соответcвует поведению `APDF`:

![](images/Pasted%20image%2020261207151415.png)

### ADM + EIF 

настроим `EIM + EIF` и модифицируем разделение по блокам:

```
/ip firewall nat

add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:5/0 to-ports=0-13106
add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:5/1 to-ports=13107-26213
add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:5/2 to-ports=26214-39321
add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:5/3 to-ports=39322-52428
add chain=srcnat action=endpoint-independent-nat protocol=udp out-interface=ether2 per-connection-classifier=both-addresses:5/4 to-ports=52429-65535

/ip firewall nat

add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 per-connection-classifier=both-addresses-and-port:5/0 to-ports=0-13106
add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 per-connection-classifier=both-addresses-and-port:5/1 to-ports=13107-26213
add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 per-connection-classifier=both-addresses-and-port:5/2 to-ports=26214-39321
add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 per-connection-classifier=both-addresses-and-port:5/3 to-ports=39322-52428
add chain=dstnat action=endpoint-independent-nat protocol=udp in-interface=ether2 per-connection-classifier=bboth-addresses-and-port:5/4 to-ports=52429-65535


```

...

Не работает, поведение `EIM + EIF` сохраняется. Возможно, это специфика `ein` в MicroTik.

Даже просто обычный `masquarade` с правилом filtering пропускать все ip, которые есть в списке, назначенные mangle, не работает...

