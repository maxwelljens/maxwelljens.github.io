---
title: "Licencjonowanie dla początkujących"
description: "Jak prawidłowo licencjonować swoje oprogramowanie i co w ogóle oznacza licencjonowanie."
date: "2022-03-22"
tags: ["poradnik", "oprogramowanie"]
cover:
  image: /images/posts/licensing_for_beginners/card.webp
lastmod: "2025-02-02"

---

Najbardziej fundamentalnym, a zarazem poważnie lekceważonym aspektem każdego
oprogramowania jest jego licencjonowanie. Czy nam się to podoba, czy nie,
faktem jest, że wszystko, co tworzymy lub z czego chcemy korzystać, podlega
prawu autorskiemu. Co gorsza, analfabetyzm prawny stanowi ogromny problem w
środowisku wolnego oprogramowania.

Liczba programistów, którzy nie rozumieją licencjonowania, jest zatrważająca,
a niesie to ze sobą poważne konsekwencje: powszechne wykorzystywanie przez
korporacje. Kolejni twórcy raz po raz dają się nabrać.

{{< callout type="warning" >}}
TEN ARTYKUŁ NIE STANOWI PORADY PRAWNEJ. Nie jestem prawnikiem – ani byłym,
ani obecnie praktykującym. Jeśli masz wątpliwości w tej kwestii, a w grę
wchodzą wartościowe zasoby, skontaktuj się z wykwalifikowanym doradcą prawnym.
{{< /callout >}}

## Prawo autorskie

Podstawą licencjonowania jest prawo autorskie. Jeśli chcesz zrozumieć
licencje, musisz poznać podstawy prawa autorskiego. Czym ono właściwie jest?
Encyklopedia Britannica [definiuje je](https://www.britannica.com/topic/copyright)
następująco:

> **prawo autorskie** (*copyright*) – wyłączne, chronione prawem uprawnienie
> do powielania, rozpowszechniania oraz wykonywania utworu literackiego,
> muzycznego, dramatycznego lub artystycznego.
>
> Obecnie włączane zazwyczaj do szerszej kategorii regulacji znanych jako
> prawo własności intelektualnej; prawo autorskie ma na celu przede wszystkim
> ochronę artysty, wydawcy lub innego uprawnionego przed określonym,
> nieuprawnionym wykorzystaniem jego dzieła (np. powielaniem utworu w
> jakiejkolwiek formie materialnej, publikowaniem, publicznym wykonywaniem,
> filmowaniem, nadawaniem czy dokonywaniem jego adaptacji).

Podsumowując, celem prawa autorskiego jest ochrona twórcy dzieła. Osobę
posiadającą prawa autorskie nazywa się *właścicielem praw autorskich*
(uprawnionym z tytułu praw autorskich).

Jak powstają prawa autorskie i jak wchodzą w życie? Historycznie, przed
wiekami, różniło się to w zależności od krajowej jurysdykcji. Autor książki nie
miał gwarancji, że jego twórcze dzieło będzie chronione w każdym kraju. Dziś
jednak większość państw na świecie – w tym nawet Korea Północna – to
sygnatariusze [*Konwencji berneńskiej o ochronie dzieł literackich i
artystycznych*](https://www.britannica.com/topic/Berne-Convention), zwanej w
skrócie *konwencją berneńską*. Sygnatariusze *konwencji berneńskiej* tworzą
*Związek Berneński*, który według stanu na 2025 rok liczy 181 państw.

Praktyczny skutek *konwencji berneńskiej* dla zwykłego człowieka jest taki, że
do każdego stworzonego przez niego dzieła twórczego domyślnie stosuje się
najsurowszą możliwą ochronę prawnoautorską. Oznacza to, że jeśli napiszesz
książkę w USA, Niemczech, Chinach lub dowolnym innym państwie *Związku
Berneńskiego*, wszelkie prawa do tego utworu są zastrzeżone dla ciebie i
nikomu nie wolno zgodnie z prawem tworzyć na jego podstawie utworów zależnych
ani go rozpowszechniać. Dotyczy to oprogramowania, kompozycji muzycznych oraz
wszelkich innych dzieł, które lokalna jurysdykcja uznaje za „twórcze”.
Złamanie prawa autorskiego nazywa się naruszeniem praw autorskich.

Krąży jednak niefortunny, choć bardzo rozpowszechniony popkulturowy mit, że
brak monetyzacji utworu zależnego chroni przed odpowiedzialnością prawną. To
nieprawda. Nadal jest to naruszenie praw autorskich. Jeśli tworzysz „fan art”
ze świata Warhammera 40,000 albo Gwiezdnych Wojen, fakt, że nie bierzesz za to
pieniędzy, nie ma żadnego znaczenia prawnego. Prawa autorskie do Warhammera
40,000 i Gwiezdnych Wojen należą odpowiednio do firm Games Workshop i Disney, i
z punktu widzenia prawa masz obowiązek poprosić właścicieli praw o zgodę na
stworzenie utworu zależnego. Jedynym powodem, dla którego „społeczności
fanowskie” popularnych marek mogą swobodnie działać, jest fakt, że przynoszą
właścicielom praw korzyści netto. Fani nakręcają zainteresowanie, więc z
biznesowego punktu widzenia opłaca się przymykać oko na ich naruszenia. Ta
dziwna relacja symbiotyczna ma jednak przykry skutek uboczny: wypacza ludzkie
rozumienie prawa autorskiego.

## Licencjonowanie

Jak łatwo sobie wyobrazić, zastrzeżenie wszelkich praw autorskich dla siebie
jest w porządku, ale nie jest zbyt użyteczne, jeśli nie pozwolisz innym
zobaczyć – a może nawet rozpowszechniać – swojego dzieła w zamian za korzyści
finansowe. W tym miejscu wkracza licencjonowanie. To dzięki niemu możemy
udostępniać nasze projekty na GitHubie, GitLabie, Gitea czy w dowolnym innym
repozytorium Git, skąd inni mogą pobierać kod i wprowadzać do niego zmiany.

Choć kina nie posiadają praw autorskich do Gwiezdnych Wojen, wciąż mogą
wyświetlać filmy z tej serii – przynajmniej przez określony czas. Dzieje się
tak dlatego, że Disney udziela sieciom kinowym *licencji* na wyświetlanie
filmów. Zazwyczaj wiąże się to z opłatą. Licencje zawierają też zwykle szereg
warunków określających, co licencjobiorca może zrobić z licencjonowanym
dziełem. W ten sposób Disney pozwala szerokiej publiczności – w kontrolowany
sposób – konsumować swoją własność chronioną prawem autorskim. Disney może
zastrzec, że najnowszy film z serii Gwiezdnych Wojen będzie grany w kinach
tylko przez sześć miesięcy, albo narzucić niemal dowolny inny warunek, o ile
jest on prawnie wykonalny i nie narusza prawa umów.

### Oprogramowanie

Jak wyjaśniono wcześniej, w chwili stworzenia dzieła wszelkie prawa są
automatycznie zastrzeżone dla ciebie na mocy *konwencji berneńskiej*. Dotyczy
to również oprogramowania. W momencie gdy napiszesz program, nikt nie ma
prawa z niego korzystać bez twojej wyraźnej zgody. Licencja jest prawnym
sposobem udzielenia innym pozwolenia określającego, kiedy i jak mogą używać
twojego oprogramowania. Dlatego kluczowe jest, abyś wiedział, jak wybrać i
zastosować dla swojego programu licencję, która uczyni go wolnym.

Zanim jednak do tego przejdziemy, spójrzmy na ostatnią rzecz: wolne
oprogramowanie kontra oprogramowanie własnościowe. Encyklopedia Britannica
[definiuje wolne
oprogramowanie](https://www.britannica.com/science/free-software) następująco:

> **wolne oprogramowanie** (*free software*) – zasada wspierająca wolność
> użytkowników do pełnego kontrolowania swojego oprogramowania. Oprogramowanie
> uznaje się za „wolne”, jeśli twórca udostępnia je bez prawnych ograniczeń
> dotyczących jego analizowania, rozpowszechniania, modyfikowania lub
> rozpowszechniania w zmodyfikowanej formie.
>
> Promowanie i upowszechnianie wolnego oprogramowania jest głównym celem ruchu
> wolnego oprogramowania. Ruch ten narodził się w 1983 roku, kiedy programista
> Richard Stallman ogłosił zamiar stworzenia wolnego systemu operacyjnego o
> nazwie Projekt GNU. W 1985 roku Stallman założył organizację Free Software
> Foundation (FSF), która do dziś pozostaje wiodącym głosem tego ruchu.

{{< callout type="info" title="Uściślenie pojęć" >}}
Określenie „open source” bywa często używane jako synonim wolnego
oprogramowania, co jest błędem. Aby dowiedzieć się więcej, przeczytaj tekst
Richarda Stallmana [„Why Open Source Misses the Point of Free
Software”](https://www.gnu.org/philosophy/open-source-misses-the-point.html).
{{< /callout >}}

{{< callout type="info" title="Gratis a libre" >}}
**Słowo „wolne” (ang. *free*) oznacza w tym kontekście wolność, a nie brak
ceny.** Mówiąc o wolnym oprogramowaniu, mówimy o oprogramowaniu, które szanuje
wolność jednostki, na rzecz uczciwej konkurencji i przejrzystości. Język
angielski ma tu po prostu niefortunne ograniczenie, przez które słowo „free”
może oznaczać dwie różne rzeczy. W innych językach często istnieje wyraźne
rozróżnienie między tym, co wolne, a tym, co darmowe, czyli
[*gratis*](https://dictionary.cambridge.org/dictionary/english/gratis).
{{< /callout >}}

Kwestia wolnego oprogramowania i oprogramowania własnościowego wciąż budzi
kontrowersje w świecie technologii. Zwolennicy wolnego oprogramowania twierdzą,
że prawo autorskie jest przestarzałe i nie przystaje do współczesnych realiów.

Ten tekst może brzmieć mniej jak dokumentacja techniczna, a bardziej jak
felieton na blogu, ale musimy zrozumieć, że prawo nie jest nauką ścisłą.
Jednocześnie ma ono ogromne znaczenie przy tworzeniu oprogramowania. Będziemy
więc musieli przebrnąć przez trochę bardziej eseistyczny materiał, zanim
dojdziemy do konkluzji, która zadowoli umysły techniczne.

## Oprogramowanie własnościowe

Oprogramowanie własnościowe (lub o zamkniętym kodzie źródłowym) nie może być
modyfikowane ani swobodnie rozpowszechniane. To najpowszechniejszy rodzaj
oprogramowania, ponieważ wpisuje się w tradycyjne podejście do dzieł
chronionych prawem autorskim: zachowanie niemal wszystkich praw dla siebie i
dopuszczanie dostępu wyłącznie za bezpośrednią korzyścią finansową.

Jest to zrozumiałe, lecz jednocześnie rodzi pytania filozoficzne i etyczne.
Weźmy najbardziej oczywisty przykład: Windows to najczęściej używany program
własnościowy na świecie. Jeśli masz na komputerze zainstalowanego Windowsa 10,
czy wiesz, co twój komputer robi w danej chwili? Nie, ponieważ nie masz
dostępu do kodu źródłowego systemu Windows 10. A przy tym robi on niezbyt
dobre rzeczy, co pokazał Edward Snowden, ujawniając program PRISM. Microsoft i
wiele innych amerykańskich gigantów technologicznych przekazuje informacje o
tobie amerykańskiej Agencji Bezpieczeństwa Narodowego (NSA) lub innym
zachodnim służbom wywiadowczym. Dla wielu ludzi było to szokiem, ale dla
większości zwolenników wolnego oprogramowania – dokładnie tym, czego należało
się spodziewać. Z tego i wielu innych powodów zwolennicy wolnego
oprogramowania podchodzą do programów własnościowych z głęboką nieufnością.

Obawy te są całkowicie specyficzne dla oprogramowania. Prawo autorskie stoi po
stronie Microsoftu, gdy ten szpieguje użytkowników, a nawet wysyła ich dane
agencjom wywiadowczym bez ich zgody. Piosenki, książki, proza, gazety, obrazy
czy rzeźby nie potrafią cię szpiegować. Dlatego właśnie problem
licencjonowania oprogramowania jest złożony nie tylko pod względem prawnym,
ale i filozoficznym.

## Wolne oprogramowanie

Dla kontrastu, wolne oprogramowanie to oprogramowanie, które może być
swobodnie modyfikowane i rozpowszechniane przez swoich użytkowników. Masz
prawo zajrzeć do kodu źródłowego programu, zmieniać go i przekazywać dalej
według własnego uznania, bez żadnych ograniczeń. W przeciwnym razie nie jest
ono uznawane za wolne oprogramowanie.

Porównaj to z oprogramowaniem własnościowym, które większość z nas rozumie
intuicyjnie, dorastając w uprzemysłowionym społeczeństwie Zachodu. Tworzysz
rzecz, jest twoja i jesteś jej wyłącznym właścicielem. Własność prywatna jest
niezbędna dla sprawnego funkcjonowania społeczeństwa, ale w przypadku
oprogramowania ten model nie działa. Zależnie od osoby, przyczyna tego może
wydawać się niejasna. Jeśli masz trudność ze zrozumieniem, dlaczego
oprogramowanie powinno być absolutnie wolne bez żadnych wyjątków, warto
przeczytać esej Richarda Stallmana [„Why Software Should Not Have Owners”
(„Dlaczego oprogramowanie nie powinno mieć
właścicieli”)](https://www.gnu.org/philosophy/why-free.html).

Nasuwa się tu oczywiste pytanie: dlaczego właściwie miałbyś czynić swój
program wolnym? Istnieje wiele powodów, dla których jest to korzystne, nawet
jeśli nie widać tego na pierwszy rzut oka.

- **Nie musisz robić wszystkiego sam.** Programiści-ochotnicy będą rozwijać
projekt wolnego oprogramowania zupełnie za darmo. Ich jedyną motywacją jest
chęć zobaczenia, jak powstaje narzędzie, które przysłuży się nie tylko im, ale
i innym. To także sprawdzian własnych umiejętności programistycznych oraz
szansa na przyszłe możliwości zawodowe.
- **Wolne oprogramowanie sprzyja bezpieczeństwu.** Wszystkie poważne osoby
prywatne, firmy i instytucje potrzebujące rozwiązań kryptograficznych
korzystają wyłącznie z rozwiązań opartych na wolnym oprogramowaniu.
Amerykańska NSA używa algorytmu [Advanced Encryption
Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) (AES) do
szyfrowania tajnych i ściśle tajnych dokumentów rządowych. AES jest jawny i
otwarty dla wszystkich. Każdy może go przeanalizować i przetestować pod kątem
luk bezpieczeństwa. Dzięki temu AES należy do najbezpieczniejszych istniejących
rozwiązań kryptograficznych – cały świat przyglądał się jego budowie i nie
znaleziono żadnych błędów.
- **Na wolnym oprogramowaniu można zarabiać.** Powszechnym mitem jest
przekonanie, że wolnego oprogramowania nie da się spieniężyć. To nieprawda.
Jak najbardziej można udostępnić program jako wolny, a jednocześnie pobierać za
niego pieniądze. Istnieje już kilka dużych projektów działających w ten
sposób:
  - [DOOM](https://github.com/id-Software/DOOM): Kod gry jest wolny, ale
  zasoby graficzne i dźwiękowe wciąż są objęte prawem autorskim i nie są wolne
  (ani pod względem ceny, ani swobody użycia). Innymi słowy, za oprawę
  artystyczną nadal trzeba zapłacić.
  - [Mindustry](https://github.com/Anuken/Mindustry): Gra jest wolna, ale
  możesz kupić jej licencję na Steamie, by uzyskać dodatkowe funkcje.
  - [Zrhythm](https://www.zrythm.org/en/index.html): Program jest wolny, ale za
  gotowe pliki wykonywalne trzeba zapłacić. Oznacza to, że jeśli masz
  odpowiednią wiedzę techniczną, możesz po prostu skompilować pliki wykonywalne
  samodzielnie i uniknąć kosztów.
- **Wolne oprogramowanie chroni prawa użytkownika końcowego.** W większości
przypadków po zakupie produktu jesteś zmuszony polegać na ciągłym wsparciu
producenta. Na przykład jeśli kupisz Mercedesa i coś się w nim zepsuje,
najpewniej będziesz musiał udać się do najbliższego autoryzowanego serwisu
Mercedesa. W przypadku wolnego oprogramowania użytkownik końcowy nie tylko
może samodzielnie naprawić błędy programu, ale też sprawdzić, czy program robi
dokładnie to, co powinien. Przy oprogramowaniu własnościowym jest to
zazwyczaj niemożliwe do zweryfikowania. Jeśli z programem własnościowym dzieje
się coś złego, jesteś na łasce firmy, która za nim stoi.

To tylko niektóre powody, dla których zwolennicy wolnego oprogramowania
wybierają ten model. Wystarczy zajrzeć na [GitHuba](https://github.com/) – to
największy serwis z wolnym oprogramowaniem na świecie.

## Licencje wolnego oprogramowania

W przeciwieństwie do licencji własnościowych, licencje wolnego oprogramowania
dają każdemu warunkowy dostęp do kodu źródłowego. Licencje te można stosować
do wszelkich rodzajów twórczości, ale zazwyczaj używa się ich dla
oprogramowania. Unia Europejska prowadzi [interaktywną
listę](https://joinup.ec.europa.eu/collection/eupl/solution/joinup-licensing-assistant/jla-find-and-compare-software-licenses)
różnych znanych licencji wolnego oprogramowania. Oto wyselekcjonowane
zestawienie trzech najlepszych licencji, które chronią prawa zarówno autora,
jak i użytkowników końcowych:

- **[GNU General Public License v3](https://www.gnu.org/licenses/gpl-3.0.en.html) (GPL-3.0)**
  - **Można:** Używanie/powielanie, Rozpowszechnianie, Modyfikowanie/łączenie, Użytek komercyjny, Korzystanie z patentów, Udzielanie gwarancji
  - **Trzeba:** Informacja o prawach autorskich, Wskazanie zmian, Ujawnienie kodu źródłowego, Copyleft / na tych samych warunkach, Dołączenie licencji
- **[European Union Public Licence 1.2](https://www.eupl.eu/1.2/en) (EUPL-1.2)**
  - **Można:** Używanie/powielanie, Rozpowszechnianie, Modyfikowanie/łączenie, Użytek komercyjny, Korzystanie z patentów, Udzielanie gwarancji
  - **Trzeba:** Informacja o prawach autorskich, Brak tantiem, Wskazanie zmian, Ujawnienie kodu źródłowego, Copyleft / na tych samych warunkach, SaaS/sieć, Dołączenie licencji
- **[Mozilla Public License 2.0](https://www.mozilla.org/en-US/MPL/) (MPL-2.0)**
  - **Można:** Używanie/powielanie, Rozpowszechnianie, Modyfikowanie/łączenie, Użytek komercyjny, Korzystanie z patentów, Udzielanie gwarancji
  - **Trzeba:** Informacja o prawach autorskich, Ujawnienie kodu źródłowego, Copyleft / na tych samych warunkach, Słabszy copyleft, Dołączenie licencji

Istnieje kilka prawnie uznanych – czyli „poprawnych” – sposobów licencjonowania
programu. Aby dowiedzieć się więcej, [przeczytaj ten
poradnik](https://www.gnu.org/licenses/gpl-howto.html). Zawarte tam wskazówki
odnoszą się do każdej innej licencji, której używasz do oprogramowania. Jeśli
zastosujesz się do tych zaleceń, twój program powinien być prawnie
zabezpieczony. Zadbaj o to, aby licencja była jak najlepiej widoczna, tak by
zarówno użytkownicy końcowi, jak i osoby próbujące nadużywać twojej pracy
rozumieli, że twoje prawa są chronione.

## Oprogramowanie a współczesne prawo autorskie

Jeśli nie obchodzą cię szczegóły licencjonowania i chcesz po prostu
zabezpieczyć swój program, użycie jednej z wymienionych wyżej licencji w
zupełności wystarczy. W przeciwnym razie warto znać istotne problemy wynikające
z tego, jak licencjonowanie oprogramowania funkcjonuje w ramach dzisiejszego
prawa autorskiego. Jak wspomniałem wcześniej, oprogramowanie jest nietypowym
medium, a prawo autorskie nie zostało zaprojektowane tak, by traktować je
sprawiedliwie – przynajmniej sprawiedliwie z perspektywy odbiorcy.

Kluczem do zrozumienia licencji wolnego oprogramowania jest świadomość, że to
niezdarna prowizorka. Swoisty hak na prawo autorskie. Skleja ona współczesne
potrzeby programowania i internetu ze starymi, sztywnymi, przestarzałymi
przepisami sprzed ponad stu lat. Oto co to oznacza w praktyce:

Technicznie rzecz biorąc, właścicielem praw autorskich do jądra Linux wciąż
jest Linus Torvalds. Jednak za pośrednictwem licencji GNU General Public
License 2.0 (GPL-2.0) udziela on warunkowego dostępu do kodu jądra.
Najważniejszym warunkiem tej licencji jest to, że każda osoba rozpowszechniająca
lub modyfikująca jądro musi udostępniać swoją wersję lub modyfikacje również
na licencji GPL-2.0. W ten sposób wszystkie wersje pochodne jądra automatycznie
podlegają tej samej licencji, bo wymaga tego sama treść umowy licencyjnej. Ta
„prawna wirusowość” sprawia, że jądro jest chronione i zachowuje tę ochronę
przy wszelkich kolejnych modyfikacjach. Jaką rolę w tym wszystkim odgrywa Linus
Torvalds jako właściciel praw autorskich? Właśnie o to chodzi, że żadną – a
przynajmniej żadną istotną. Fakt posiadania przez niego praw autorskich nie ma
znaczenia, bo warunki licencji nie dają mu żadnych specjalnych przywilejów. Nie
ma tam klauzuli pozwalającej mu cofnąć udzieloną licencję na dostęp do jądra.
Linux pozostanie wolny na zawsze.

A mimo to musi figurować jako właściciel praw autorskich, ponieważ z prawnego
punktu widzenia właścicielem praw nie może być „nikt”. Taka koncepcja po
prostu nie istnieje w prawie autorskim – nigdy wcześniej w historii nie była
potrzebna w żadnym scenariuszu.

## Idiotyczne licencje

Nie wszystkie licencje są sobie równe i na niektóre powinieneś uważać.
GPL-3.0, EUPL-1.2 i MPL-2.0 są najlepsze, ponieważ gwarantują najszerszy
zakres praw zarówno autorowi, jak i użytkownikom końcowym. Istnieją jednak
licencje, które nie robią żadnej z tych rzeczy. Oto kilka z nich, choć lista ta
w żadnym razie nie jest wyczerpująca:
- Apache License, Version 2.0
- BSD Zero Clause License
- BSD 2-Clause „Simplified” License
- BSD 3-Clause Clear License
- MIT License

Co jest nie tak z tymi licencjami? Problem jest dość prosty: ich warunki *nie
wymagają*, aby wszystkie modyfikacje programu podlegały tej samej licencji.
Oznacza to, że jeśli ktoś weźmie na przykład kod na licencji MIT i wprowadzi
do niego zmiany, może objąć *wszystkie* swoje modyfikacje *dowolną* licencją –
niezależnie od tego, czy będzie ona własnościowa, czy nie. Nazywa się to
*licencją permisywną* albo *idiotyczną licencją*, ponieważ gubi ona [cały
sens](https://www.gnu.org/philosophy/open-source-misses-the-point.en.html)
otwierania kodu źródłowego. Inaczej mówiąc, takie programy po prostu nie są
wolnym oprogramowaniem. Nie spełniają definicji wolnego oprogramowania.

Aby unaocznić, jak katastrofalnie bezużyteczna potrafi być idiotyczna
licencja, wystarczy spojrzeć na historię Andrew Tanenbauma i jego projektu
MINIX. MINIX to system operacyjny udostępniony na jednej z odmian licencji BSD
i – przy całkowitej nieświadomości Tanenbauma – został wykorzystany przez firmę
Intel w jej układzie [Management
Engine](https://www.fsf.org/blogs/sysadmin/the-management-engine-an-attack-on-computer-users-freedom).
Management Engine, w skrócie ME, to mikrosystem operacyjny działający na
każdym współczesnym procesorze Intela. Nikt nie wie, co dokładnie robi, a
teoretycznie może być używany przez rządy lub wystarczająco biegłych hakerów
do wykradania kluczy kryptograficznych bądź innych niecnych działań, na które
żaden zdrowy na umyśle człowiek by się nie zgodził. Intel miał pełne prawo
wykorzystać MINIX-a do zbudowania na nim ME. Żaden zapis licencji BSD nie zmusza
Intela do ujawnienia kodu źródłowego, swoich poprawek ani nawet licencjonowania
zmian na tej samej licencji. Tanenbaum nie miał pojęcia, że MINIX został użyty
do tego celu, aż do kilku lat po fakcie.

Tanenbaum odczuwał z tego powodu wewnętrzny konflikt, odkąd dowiedział się, że
MINIX stał się czołowym narzędziem szpiegowskim na świecie. Żałuje wyboru
idiotycznej licencji dla swojego oprogramowania, choć niekiedy próbuje
tłumaczyć tę katastrofalną, nieprzemyślaną decyzję jako coś nieuniknionego:

> Wielu ludziom (w tym mnie) w ogóle nie podoba się pomysł istnienia tam
> wszechpotężnego modułu zarządzającego (ponieważ to potencjalna luka
> bezpieczeństwa i już u podstaw niebezpieczny pomysł), ale to decyzja
> biznesowa Intela i osobna kwestia względem samego kodu, na którym działa.
> Tak duża firma jak Intel z pewnością napisałaby własny system operacyjny,
> gdyby musiała.
>
> --- Andrew Tanenbaum

Tanenbaum ma rację, że Intel w którymś momencie napisałby własny system
operacyjny, by uczynić z niego sprzętowy program szpiegujący na wszystkich
swoich produktach, ale nie zmienia to faktu, że za narodziny ME odpowiada jedna
osoba: Tanenbaum. Gdyby MINIX był objęty na przykład licencją GPL-3.0, Intel
byłby zmuszony ujawnić kod źródłowy ME, wszystkie wprowadzone modyfikacje,
wskazać Tanenbauma jako właściciela praw autorskich oraz spełnić wiele innych
ważnych wymogów. Gdyby Intel nie chciał brać na siebie tak ogromnego ryzyka
prawnego, musiałby wydać własne pieniądze, czas i zasoby ludzkie na stworzenie
nowej, własnościowej alternatywy od zera. Kosztowałoby to mnóstwo pieniędzy,
ale dzięki Tanenbaumowi zaoszczędzili sobie tego wszystkiego. Brawo,
Tanenbaum.

Podsumowując, każdy, kto tworzy jakiekolwiek oprogramowanie, musi unikać
idiotycznych licencji. Licencja MIT jest [najczęściej
stosowaną](https://github.blog/2015-03-09-open-source-license-usage-on-github-com/)
licencją, co samo w sobie dobitnie świadczy o tym, jak poważnym problemem w
inżynierii oprogramowania jest analfabetyzm prawny. Nie popełniaj tego samego
błędu i wybierz dla swojej pracy odpowiednią licencję.
