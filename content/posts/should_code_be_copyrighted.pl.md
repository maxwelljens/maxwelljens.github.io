---
title: "Czy kod powinien podlegać prawu autorskiemu?"
description: "Rozważania nad tym, czy prawo autorskie, stworzone z myślą o dziełach twórczych, powinno mieć zastosowanie do czegoś tak funkcjonalnego i matematycznego jak kod źródłowy."
tags: ["oprogramowanie", "technologia", "polityka"]
cover:
  image: /images/posts/should_software_be_copyrighted/card.jpg
date: 2026-05-14

---

Prawo autorskie to pojęcie, z którym większość programistów styka się na co
dzień, niezależnie od tego, czy zdają sobie z tego sprawę, czy nie. Każde
repozytorium, każda biblioteka, każdy framework... wszystkie posiadają
licencję, która dyktuje, co wolno, a czego nie wolno z nimi robić. Wrosło to w
nowoczesne wytwarzanie oprogramowania tak głęboko, że mało kto zatrzymuje się,
by zakwestionować samo podstawowe założenie: **czy kod w ogóle powinien podlegać
ochronie prawnoautorskiej?**

Aby zapoznać się z podstawami prawa autorskiego i tym, jak w praktyce działa
licencjonowanie oprogramowania, zajrzyj do mojego wcześniejszego artykułu:
[Licencjonowanie dla początkujących](/posts/licensing_for_beginners). W
skrócie wygląda to tak: w chwili stworzenia dzieła wszelkie prawa zostają
automatycznie zastrzeżone dla ciebie na mocy konwencji berneńskiej. Następnie
używasz licencji, by udzielić innym zgody na korzystanie z tego dzieła, jego
modyfikowanie lub rozpowszechnianie. Cała ta konstrukcja opiera się jednak na
założeniu, które zasługuje na krytyczną analizę – mianowicie na założeniu, że
kod jest w ogóle dziełem *twórczym*, zasługującym na ochronę prawa autorskiego.

## Co sprawia, że dzieło jest „twórcze”?

Prawo autorskie istnieje po to, by chronić twórczą ekspresję. Literaturę,
muzykę, malarstwo, film. To nie budzi kontrowersji. Kontrowersje zaczynają się
wtedy, gdy rozciągamy tę logikę na oprogramowanie, ponieważ kod różni się
fundamentalnie od każdego innego medium, z myślą o którym tworzono prawo
autorskie.

Powieść przekazuje idee, emocje i narrację. Dwóch autorów piszących o tym samym
wydarzeniu historycznym stworzy zupełnie różne dzieła. Natomiast dwóch
programistów implementujących tę samą funkcję matematyczną napisze kod, który
na poziomie strukturalnym będzie identyczny. Różnica składni między językami
programowania przypomina różnicę między zapisem „2 + 2 = 4” a „dwa plus dwa
równa się cztery”, odwrotną notacją polską czy czymkolwiek innym. Nie są to
dwie odrębne ekspresje twórcze: to jedna prawda matematyczna wyrażona w dwóch
różnych notacjach.

Prawo autorskie opiera się na kategorycznym rozróżnieniu: dzieła twórcze
otrzymują ochronę prawnoautorską; dzieła funkcjonalne (użytkowe) – patenty.
Projekt mostu jest funkcjonalny. Przepis na ciasto jest funkcjonalny. Wzór
matematyczny jest funkcjonalny. Żadnej z tych rzeczy nie można objąć prawem
autorskim. A mimo to oprogramowanie, które nie jest niczym więcej niż
rozbudowaną sekwencją instrukcji matematycznych, zostało na siłę wepchnięte do
szufladki z napisem „utwór literacki” – z braku lepszej kategorii prawnej.

## Kod to matematyka

U swoich podstaw kod źródłowy jest zbiorem instrukcji do wykonania przez
komputer. W praktyce jest nieodróżnialny od algorytmu matematycznego. Spójrzmy
na poniższy przykład:

```go
func fibonacci(n int) int {
    if n <= 1 {
        return n
    }
    return fibonacci(n-1) + fibonacci(n-2)
}
```

Nie jest to dzieło twórcze w żadnym sensownym znaczeniu tego słowa. To
bezpośrednia implementacja ciągu matematycznego znanego od XIII wieku. Tę samą
funkcję można zapisać w kilkunastu różnych językach programowania – w każdym
będzie wyglądać nieco inaczej, ale wszystkie wyrażają ten sam leżący u podstaw
algorytm. Jeśli przetłumaczę powieść z angielskiego na polski, stworzę utwór
zależny, który wymaga zgody pierwotnego autora. Ale jeśli przetłumaczę algorytm
z Pythona na Go, czy zrobiłem coś twórczego? Czy po prostu przepisałem prawdę
matematyczną w innej notacji?

Nie jest to pytanie czysto teoretyczne. W 2014 roku [dwa amerykańskie sądy
okręgowe orzekły w sprawie *Oracle v.
Google*](https://en.wikipedia.org/wiki/Google_LLC_v._Oracle_America,_Inc.), że
struktura, sekwencja i organizacja API mogą podlegać prawu autorskiemu. Decyzja
ta słusznie wywołała wstrząs w branży IT, ponieważ sugerowała, że sam sposób
uporządkowania kodu – czyli hierarchia pakietów, klas i metod – może zostać
uznany za ekspresję twórczą, a nie funkcjonalną. Potrzeba było lat procesów
sądowych i orzeczenia Sądu Najwyższego z 2021 roku, by ustalić, że w tym
konkretnym przypadku zastosowanie miał dozwolony użytek (*fair use*).
Fundamentalne pytanie, czy API w ogóle mogą podlegać prawu autorskiemu,
pozostaje nierozstrzygnięte w wielu jurysdykcjach, zarówno w Stanach
Zjednoczonych, jak i poza nimi.

{{< callout type="warning" >}}
Jeśli napiszę funkcję o nazwie `calculateTax(income)`, która oblicza podatek
dochodowy na podstawie rządowego wzoru, czy wyrażam w ten sposób swoją
kreatywność? Czy po prostu koduję obiektywną zależność matematyczną, która daje
ten sam wynik niezależnie od tego, kto ją zapisze?
{{< /callout >}}

## Co powiedział Stallman

[Richard Stallman](https://en.wikipedia.org/wiki/Richard_Stallman), założyciel
Projektu GNU i Free Software Foundation, spędził dekady na argumentowaniu
przeciwko obejmowaniu oprogramowania prawem autorskim. Jego esej z 1992 roku
[„Why Software Should Be Free” („Dlaczego oprogramowanie powinno być
wolne”)](https://web.archive.org/web/20000519001416/http:/www.gnu.org/philosophy/shouldbefree.html)
pozostaje najbardziej wyczerpującym wystąpieniem przeciwko własności
oprogramowania, jakie kiedykolwiek napisano. Warto przyjrzeć się jego
argumentom nie dlatego, że jest nieomylny, lecz dlatego, że przemyślał ten
problem głębiej i dłużej niż niemal ktokolwiek inny.

### Obalenie argumentów właścicieli

Stallman wyróżnia dwa argumenty, którymi właściciele oprogramowania najczęściej
bronią swojej władzy: argument emocjonalny oraz ekonomiczny.

Argument emocjonalny brzmi mniej więcej tak: *„Włożyłem w ten program swój
pot, serce i duszę. Wypłynął ze mnie i jest mój!”* Stallman zbywa to jako
przywiązanie, które programiści pielęgnują tylko wtedy, gdy im to pasuje.
Zauważmy, jak chętnie ci sami programiści zrzekają się wszelkich praw na rzecz
wielkiej korporacji w zamian za pensję – i w tym momencie emocjonalne
przywiązanie w tajemniczy sposób wyparowuje. Wielcy artyści i rzemieślnicy
średniowiecza nawet nie podpisywali swoich dzieł. Liczyło się to, że praca
została wykonana, oraz cel, któremu miała służyć.

Argument ekonomiczny jest bardziej podstępny: *„Jeśli nie pozwolicie mi bogacić
się na programowaniu, to w ogóle przestanę programować. Zostaniecie bez żadnych
programów!”* Stallman nazywa to blefem, ale co ważniejsze, wytyka błąd logiczny
w samym sformułowaniu tego zarzutu. Argument ten zestawia ze sobą jedynie dwa
scenariusze: oprogramowanie własnościowe albo brak oprogramowania. Zakłada z
góry, że nie istnieją żadne inne możliwości. Jest to klasyczne założenie tezy,
którą dopiero należy udowodnić (*petitio principii*). Powiązanie między
tworzeniem oprogramowania a jego własnością nie jest wcale nieodłączne. Jest ono
jedynie skutkiem konkretnej polityki prawnej, którą właśnie poddajemy ocenie.

### Analogia do płatnych dróg

Aby zilustrować, dlaczego ma to znaczenie, Stallman odwołuje się do analogii z
budową dróg. Można by finansować wszystkie drogi, stawiając na każdym
skrzyżowaniu bramki z opłatami. Stanowiłoby to potężną zachętę do ulepszania
dróg, jednak bramka poboru opłat jest sztuczną przeszkodą dla płynnej jazdy.
Sztuczną, ponieważ nie wynika ze sposobu działania dróg ani samochodów. Drogi
bez bramek są tańsze w budowie, tańsze w utrzymaniu, bezpieczniejsze i
wygodniejsze w użyciu. Płatna droga nie jest tak dobra jak darmowa.

> *„Kiedy zwolennicy bramek z opłatami proponują je jako zwykły sposób na
> pozyskanie funduszy, wypaczają dostępny wybór. Bramki rzeczywiście przynoszą
> pieniądze, ale robią też coś jeszcze: w rezultacie degradują drogę”.*

Prawo autorskie w odniesieniu do oprogramowania jest taką właśnie bramką poboru
opłat na informacyjnej autostradzie. Przynosi zyski części twórców, ale kosztem
degradacji dokładnie tego, co miało wspierać.

### Trzy poziomy szkód

Główna teza Stallmana głosi, że prawo autorskie dotyczące oprogramowania
wyrządza trzy narastające poziomy szkód materialnych, a każdemu z nich
towarzyszy odpowiadająca mu szkoda psychospołeczna:

1. **Mniej osób korzysta z programu.** Koszt krańcowy kopii programu jest bliski
zeru, więc na wolnym rynku jego cena również wynosiłaby niemal zero. Opłata
licencyjna jest poważnym czynnikiem zniechęcającym. Za każdym razem, gdy ktoś
rezygnuje z używania programu, ponieważ nie stać go na licencję lub nie potrafi
uzasadnić tego wydatku, społeczeństwo traci wartość, a nikt na tym nie zyskuje.
   - Szkoda psychospołeczna: podpisanie umowy licencyjnej oznacza złożenie
   obietnicy, że pozbawisz sąsiada dostępu do programu, abyś sam mógł mieć
   kopię. Niszczy to ducha wspólnotowego. Wielu użytkowników ignoruje licencje i
   mimo wszystko dzieli się programami, ale odczuwa z tego powodu poczucie winy.
   Są zmuszeni wybierać między byciem dobrym sąsiadem a byciem praworządnym
   obywatelem.

2. **Użytkownicy nie mogą dostosowywać ani naprawiać programu.** Większość
oprogramowania własnościowego dystrybuuje się w postaci nieprzejrzystego kodu
binarnego; kod źródłowy trzymany jest w tajemnicy. Jeśli program ma błąd lub
brakuje mu jakiejś funkcji, nie możesz go naprawić. Stallman przywołuje
historię z lat 80., kiedy laboratorium AI na MIT otrzymało od firmy Xerox
drukarkę laserową działającą na oprogramowaniu własnościowym. Naukowcy nie
mogli dodać funkcji powiadomień, które na starej drukarce uważali za oczywiste
– takich jak sygnał zakończenia druku czy powiadomienie o zacięciu papieru.
Drukarka często stała nienaprawiona przez godzinę. Programiści systemowi na MIT
byli równie zdolni co inżynierowie Xeroxa, ale Xerox celowo uniemożliwił im
naprawę problemów.
   - Szkoda psychospołeczna: życie w domu, w którym nie wolno przestawiać mebli,
   działa demoralizująco. Stallman każe nam wyobrazić sobie, co by było, gdyby w
   ten sam sposób chomikowano przepisy kulinarne. *„Jak zmienić ten przepis,
   żeby pominąć sól?”* – *„Jak śmiesz obrażać mój przepis?! Mogę wprowadzić
   taką zmianę za marne 50 tysięcy dolarów. Może znajdę dla ciebie czas za
   jakieś dwa lata”.*

3. **Inni programiści nie mogą uczyć się z istniejącej pracy ani na niej
budować.** Rozwój oprogramowania był niegdyś procesem ewolucyjnym: jedna osoba
brała istniejący program i modyfikowała go do nowego celu, a potem robiła to
kolejna. Własność to uniemożliwia, zmuszając za każdym razem do zaczynania od
zera. Stallman zauważa, że spotykał błyskotliwych studentów informatyki, którzy
nigdy w życiu nie widzieli kodu źródłowego dużego programu. Nie są w stanie
nauczyć się budowania wielkich systemów, bo nie mogą zobaczyć, jak zrobili to
inni. W każdej dziedzinie intelektualnej wspina się na wyżyny, stojąc na
ramionach poprzedników. Tymczasem w świecie oprogramowania można stanąć co
najwyżej na ramionach kolegów z własnej firmy.
   - Szkoda psychospołeczna: zniszczenie współpracy naukowej. Japońscy
   oceanografowie, opuszczając podczas II wojny światowej swoje laboratorium na
   jednej z wysp Pacyfiku, starannie zabezpieczyli swoje badania dla
   nadciągających amerykańskich marines i zostawili kartkę z prośbą, by dobrze
   się nimi zaopiekowali. Konflikt o zysk zniszczył to, co oszczędził nawet
   konflikt zbrojny między narodami.

### Rzeczywistość konstytucyjna

Stallman zwraca uwagę, że Konstytucja Stanów Zjednoczonych wyraźnie stanowi, iż
prawo autorskie istnieje po to, by *wspierać postęp*, a nie nagradzać autorów.
Sąd Najwyższy konsekwentnie podtrzymywał tę wykładnię, [stwierdzając w sprawie
*Fox Film v. Doyal*](https://en.wikipedia.org/wiki/Fox_Film_Corp._v._Doyal), że
„jedynym interesem Stanów Zjednoczonych i nadrzędnym celem przyznania monopolu
[prawa autorskiego] są powszechne korzyści czerpane przez społeczeństwo z pracy
autorów”. Prawo autorskie jest tymczasowym, nadanym przez państwo monopolem o
konkretnym celu publicznym, a nie prawem naturalnym. W [czasach podpisywania
konwencji berneńskiej](https://en.wikipedia.org/wiki/Berne_Convention) (lata
80. XIX wieku) absolutnie nikt nie wyobrażał sobie, by ochrona prawnoautorska
[trwała ponad 100
lat](https://www.lesswrong.com/posts/z766eMZavaTuCqGqL/when-should-copyright-get-shorter),
a tym bardziej była zbywalna.

{{< figure src="/images/posts/should_software_be_copyrighted/copyright_graph.png" attr="Wydłużanie czasu trwania ochrony prawnoautorskiej na przestrzeni lat w Stanach Zjednoczonych." >}}

### Dlaczego więc nie wyprowadzisz się do Rosji?

Stallman uprzedza częstą ripostę: że jego poglądy przypominają znienawidzony
komunizm. Odwraca to oskarżenie o sto osiemdziesiąt stopni:

> *„Komunizm praktykowany w Związku Radzieckim był systemem centralnego
> sterowania, w którym wszelka działalność była regulowana rzekomo dla
> wspólnego dobra, a w rzeczywistości dla korzyści członków partii
> komunistycznej. I gdzie sprzęt do kopiowania był pilnie strzeżony, by
> zapobiegać nielegalnemu powielaniu. Amerykański system własności
> intelektualnej sprawuje centralną kontrolę nad dystrybucją programów i
> strzeże sprzętu za pomocą automatycznych zabezpieczeń przed kopiowaniem. Ja
> natomiast pracuję nad zbudowaniem systemu, w którym ludzie mają swobodę
> decydowania o własnych czynach; w szczególności swobodę pomagania sąsiadom
> oraz swobodę zmieniania i ulepszania narzędzi, z których korzystają na co
> dzień. Systemu opartego na dobrowolnej współpracy i decentralizacji. Zatem
> jeśli mamy oceniać poglądy według ich podobieństwa do radzieckiego
> komunizmu, to komunistami są właśnie właściciele oprogramowania”.*

### Cztery wolności

Sformułowane przez Stallmana *cztery podstawowe wolności* pozostają
najjaśniejszym określeniem tego, co w praktyce oznacza wolność oprogramowania:

| Wolność | Prawo |
|---------|-------|
| **0** | Uruchamianie programu w dowolnym celu |
| **1** | Analizowanie i modyfikowanie kodu źródłowego |
| **2** | Rozpowszechnianie kopii |
| **3** | Rozpowszechnianie własnych zmodyfikowanych wersji |

Prawo autorskie w obecnej formie egzekwowania jest fundamentalnie nie do
pogodzenia z tymi wolnościami. Odpowiedź Stallmana, czyli licencje copyleft,
była błyskotliwym wywróceniem systemu: wykorzystaniem prawa autorskiego do
gwarantowania wolności zamiast jej ograniczania. Ale sama konieczność stosowania
takiego obejścia uwypukla problem. Gdyby kod w ogóle nie podlegał prawu
autorskiemu, nie byłoby potrzeby tworzenia licencji mających to prawo obchodzić.

## Rosyjskie doświadczenia

Często zwraca się uwagę – między innymi robi to sam Stallman – że Rosja
historycznie przyjęła inne podejście do praw autorskich w przypadku
oprogramowania. Choć sytuacja prawna w Rosji jest bardziej złożona, niż sugeruje
obiegowa opinia, rosyjskie prawo rzeczywiście uznaje oprogramowanie za utwór
literacki w ramach tamtejszego kodeksu cywilnego, a kraj ten jest sygnatariuszem
konwencji berneńskiej. Prawdą jest jednak również to, że egzekwowanie tych
przepisów było tam notorycznie słabe. [W latach 90. i przez znaczną część
pierwszej dekady XXI wieku wskaźnik piractwa komputerowego w Rosji szacowano na
ponad
90%](https://scholarship.law.duke.edu/cgi/viewcontent.cgi?referer=&httpsredir=1&article=1197&context=lcp).

A mimo to Rosja wydała na świat Yandeksa, Kaspersky'ego, VK, Telegrama i prężnie
rozwijający się sektor technologiczny. Firmy te nie tylko przetrwały bez
rygorystycznego egzekwowania praw autorskich, ale wręcz rozkwitły. Yandex
konkuruje z Google[^1] na rosyjskim rynku wyszukiwarek. Kaspersky to
rozpoznawalna na całym świecie marka z branży cyberbezpieczeństwa. Teza, że
słabe egzekwowanie praw autorskich zabija innowacje, stoi w sprzeczności z tymi
faktami. Tym, co rzeczywiście się zmienia, jest model biznesowy. Kiedy nie
możesz polegać na prawie autorskim jako tarczy chroniącej twój produkt, musisz
konkurować jakością, obsługą i ciągłym rozwojem, a nie groźbami prawnymi i
opłatami licencyjnymi.

[^1]: Yandex ma nawet lepsze wyszukiwanie wsteczne obrazów, ponieważ Google
celowo okroiło możliwości swojej wyszukiwarki obrazów po tym, [jak wielokrotnie
błędnie oznaczała murzynów jako
goryle](https://www.nytimes.com/2023/05/22/technology/ai-photo-labels-google-apple.html).

Uczciwość nakazuje przyznać, że obraz ten nie jest całkowicie różowy. Rosyjskie
stowarzyszenia branży IT zwracały uwagę, że słabe egzekwowanie praw autorskich
potrafi uderzać także w rodzimych twórców, którzy muszą konkurować z darmowymi,
pirackimi kopiami zagranicznego oprogramowania. Faktem pozostaje jednak, że
wielomiliardowa branża IT narodziła się w kraju, w którym przez całe dekady
prawo autorskie w odniesieniu do oprogramowania było w praktyce opcjonalne. Nie
jest to więc argument czysto teoretyczny, lecz obserwacja empiryczna oparta na
potężnym studium przypadku (byłego supermocarstwa liczącego 140 milionów
ludzi).

## Ironia sprzeciwu wobec AI

Być może najbardziej wymownym testem rzeczywistych przekonań ludzi na temat praw
autorskich do kodu jest niedawna panika
wokół kodu generowanego przez sztuczną inteligencję.

Przed pojawieniem się dużych modeli językowych, takich jak Claude czy DeepSeek,
w wielu środowiskach programistycznych dominowało przekonanie, że kod powinien
być otwarty, wolny i dostępny dla wszystkich. Powszechną Licencję Publiczną
GNU noszono na sztandarach. Hasło „informacja chce być wolna” traktowano niemal
jak mantrę. Firmy pokroju Microsoftu wyśmiewano za ich zamknięte, własnościowe
praktyki.

Wtedy przyszła sztuczna inteligencja i wytrenowała się na publicznie
dostępnym kodzie. Kodzie często udostępnianym na liberalnych licencjach, takich
jak MIT, Apache czy BSD. I nagle wielu z tych samych ludzi, którzy wcześniej
zachwalali [„open
source”](https://web.archive.org/web/20260509070913/https://www.gnu.org/philosophy/open-source-misses-the-point.en.html),
zaczęło argumentować, że kodu *nie wolno* wykorzystywać w określony sposób. Że
trenowanie AI na publicznym kodzie to „kradzież”. Że to, co generują modele AI,
jest w jakiś sposób nieuprawnione, ponieważ powstało na podstawie przykładów
napisanych przez ludzi.

To stanowisko wewnętrznie sprzeczne. Nie można jednocześnie twierdzić, że kod
powinien być ogólnodostępny, by każdy mógł go czytać, uczyć się z niego i na nim
budować – co ruch open source robił od zawsze – a zaraz potem utrzymywać, że
czytanie tego samego kodu i uczenie się z niego przez AI to coś zupełnie
innego. Sztuczna inteligencja robi dokładnie to samo, co człowiek przeglądający
GitHuba: czyta kod, wyłapuje wzorce i wykorzystuje zdobytą wiedzę do pisania
nowego kodu. Jeśli kod ma charakter funkcjonalny i matematyczny, jak dowodziłem
wyżej, to uczenie się z niego przez AI nie różni się od uczenia się człowieka.
A jeśli kod jest dziełem twórczym i podlega prawu autorskiemu, to cały ruch
open source stoi na chwiejnych podstawach prawnych, bo każdy otwarty projekt
czerpie z niezliczonych wcześniejszych prac, których autorzy nigdy nie wyrazili
wyraźnej zgody na takie wykorzystanie.

Środowisko anty-AI nie może zjeść ciastka i mieć ciastka. Ta sama logika, która
uzasadnia open source – czyli traktowanie kodu jako wspólnego zasobu, z którego
korzystają wszyscy – uzasadnia również trenowanie AI. Fakt, że wywołuje to u
niektórych dyskomfort, nie oznacza, że mylą się w samej kwestii prawa
autorskiego, ale obnaża, że ich sprzeciw ma charakter emocjonalny, a nie
pryncypialny. Zdaje się on również wynikać w dużej mierze z bardzo ograniczonego
i powierzchownego zrozumienia tego, [jak w ogólności działają generatywne sieci
przeciwstawne (GAN)](https://aws.amazon.com/what-is/gan/).

{{< callout type="important" title="Kwestia konsekwencji" >}}
1) Jeśli uważasz, że kod jest na tyle twórczy, by podlegać prawu autorskiemu,
to licencjonowanie open source jest zbudowane na piasku, ponieważ każdy projekt
wolnego oprogramowania czerpie pomysły i wzorce z wcześniejszych dzieł
twórczych bez wyraźnej zgody ich autorów.

2) Jeśli uważasz, że kod jest funkcjonalny i powinien być wolny, to trenowanie
AI nie jest kradzieżą. Jest dokładnie tym, o co ruch open source walczył od
zawsze.

Te dwa stanowiska wzajemnie się wykluczają. Wybierz jedno – i tylko jedno.
{{< /callout >}}

Kontrargumentem wobec powyższego jest twierdzenie, że korporacje mogą używać AI
jako darmowej przepustki zapewniającej „czyste” prawa autorskie, by potem
wykorzystać wygenerowany kod we własnym, zamkniętym oprogramowaniu. Rzeczywiście,
Microsoft i wielu innych gigantów technologicznych zdaje się wykorzystywać AI
właśnie w taki sposób.

I dokładnie dlatego oprogramowanie w ogóle nie powinno podlegać prawu
autorskiemu – tak aby kod własnościowy przestał istnieć. Likwidacja praw
autorskich do oprogramowania wyeliminowałaby tę kategorię nadużyć za jednym
zamachem.

## Podsumowanie

Prawo autorskie w odniesieniu do oprogramowania spoczywa na wątpliwych
fundamentach. Prawo traktuje kod jak utwór literacki, ale kod zasadniczo różni
się od literatury. Literatura wyraża idee i emocje; kod wyraża algorytmy i
procesy. Literaturę odbierają ludzie; kod wykonują maszyny. Te dwie kategorie
nie są analogiczne, a traktowanie ich w ten sposób doprowadziło do dekad
prawnego zamętu oraz systemu regulacyjnego, który wzbogaca korporacje kosztem
programistów i całego społeczeństwa.

Sukces ruchu wolnego oprogramowania, rozwój rosyjskiej branży technologicznej
mimo słabego egzekwowania praw autorskich oraz filozoficzna niespójność
stanowiska anty-AI wskazują na ten sam wniosek: system prawa autorskiego w
zastosowaniu do oprogramowania jest zepsuty. Czy rozwiązaniem jest osłabienie
ochrony prawnoautorskiej, copyleft, czy też zupełnie inne ramy prawne – to
pytanie zasługuje na poważną debatę. Dyskusja nie może się jednak zacząć, dopóki
nie przyznamy, że obecny system nie działa, a pytanie o to, czy kod w ogóle
powinien być objęty prawem autorskim, jest dalekie od rozstrzygnięcia.
