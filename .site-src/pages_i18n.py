# Translated bra size calculator pages: /es/ /fr/ /de/ /it/ /pt/ /nl/ /pl/ /sv/
# Each targets the main local search keywords (see KW) and links to the others with hreflang (lib.LANG_PAGES).
import json, os, re
from lib import *
import lib
from i18n_content import L

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n.json')))

def tr_html(lang, w):
    """Put `lang` text into every data-t element, so search engines see translated labels."""
    t = T[lang]
    w = re.sub(r'(<(\w+)[^>]*?data-t="(\w+)"(?: data-arg="([^"]*)")?[^>]*>)[^<]*(</\2>)',
               lambda m: m.group(1) + t[m.group(3)].replace('{c}', m.group(4) or '') + m.group(5), w)
    w = w.replace('<option value="EU">', '<option value="EU" selected>')   # European visitors: EU sizes first
    return w.replace('>India / Pakistan<', '>' + t['inpk'] + '<')

def tr_widget(lang, primary='EU'):
    t = T[lang]
    w = tr_html(lang, calc_widget(primary))
    w = w.replace('placeholder="e.g. ', f'placeholder="{t["eg"]} ')
    w = w.replace('>Your bra size<', '>' + t['sizeOf'].replace('{s}', 'EU') + '<')
    return w.replace('aria-label="Measurement unit"', f'aria-label="{t["in"]} / {t["cm"]}"')

# Main keywords per language (used in title, H1, description, steps and FAQs)
KW = {
 "es": ["calculadora de talla de sujetador", "calcular talla de sujetador", "cómo medir la talla de sujetador", "talla de copa", "contorno bajo el pecho"],
 "fr": ["calculateur de taille de soutien-gorge", "calculer sa taille de soutien-gorge", "comment mesurer son tour de poitrine", "taille de bonnet", "tour de dessous de poitrine"],
 "de": ["BH-Größe berechnen", "BH-Größenrechner", "BH-Größe messen", "Körbchengröße berechnen", "Unterbrustumfang"],
 "it": ["calcolo taglia reggiseno", "calcolare la taglia del reggiseno", "come misurare la taglia del reggiseno", "taglia coppa", "misura sottoseno"],
 "pt": ["calculadora de tamanho de sutiã", "como saber meu tamanho de sutiã", "como medir o tamanho do sutiã", "tamanho de bojo", "calcular tamanho de soutien"],
 "nl": ["BH-maat berekenen", "BH-maat calculator", "BH-maat meten", "cupmaat berekenen", "onderborstomvang"],
 "pl": ["kalkulator rozmiaru biustonosza", "jak dobrać rozmiar biustonosza", "jak zmierzyć rozmiar stanika", "rozmiar miseczki", "obwód pod biustem"],
 "sv": ["BH-storlek kalkylator", "räkna ut BH-storlek", "mäta BH-storlek", "kupstorlek", "underbystmått"],
}

P = {
 "es": dict(
  title="Calculadora de Talla de Sujetador: Calcula tu Talla",
  desc="Calculadora de talla de sujetador gratis: calcula tu talla y tu talla de copa en cm o pulgadas con dos medidas. Tallas EU, US, UK y tallas hermanas.",
  kicker="Calculadora de sujetador", h1="Calculadora de talla de sujetador",
  lede="Dos medidas, un minuto. Calcula tu talla de sujetador y tu talla de copa en centímetros o pulgadas, con equivalencias EU, US, UK y Australia.",
  how="Cómo medir la talla de sujetador",
  steps=["<b>Contorno bajo el pecho:</b> rodea las costillas justo debajo del pecho con la cinta bien ajustada y horizontal. Esa es tu banda.",
         "<b>Contorno de pecho:</b> mide sin apretar por la parte más llena del pecho, con un sujetador sin relleno o sin sujetador.",
         "<b>Talla de copa:</b> resta las dos medidas. Cada 2,5 cm (1 pulgada) de diferencia es una talla de copa más. La calculadora lo hace por ti."],
  faqh="Preguntas frecuentes",
  faqs=[("¿Cómo calcular la talla de sujetador?","Mide el contorno bajo el pecho y el contorno de pecho, introdúcelos en la calculadora y obtendrás tu talla en EU, US y UK. La banda sale del contorno bajo el pecho y la copa de la diferencia entre las dos medidas."),
        ("¿Cómo saber mi talla de copa?","Resta el contorno bajo el pecho del contorno de pecho. Cada 2,5 cm de diferencia equivale a una talla de copa: A, B, C, D, E y así sucesivamente."),
        ("¿Qué es una talla hermana?","Es una talla con el mismo volumen de copa en otra banda. Si bajas una banda, sube una copa (por ejemplo, de 80C a 75D). La calculadora muestra tus tallas hermanas."),
        ("¿La talla es igual en todas las marcas?","No siempre. Usa el resultado como punto de partida y prueba también tus tallas hermanas, porque cada marca y modelo ajusta un poco distinto.")]),
 "fr": dict(
  title="Calculateur de Taille de Soutien-Gorge Gratuit",
  desc="Calculateur de taille de soutien-gorge gratuit : calculez votre taille et votre bonnet en cm avec deux mesures. Tailles EU, FR, US, UK et tailles sœurs.",
  kicker="Calculateur de soutien-gorge", h1="Calculateur de taille de soutien-gorge",
  lede="Deux mesures, une minute. Calculez votre taille de soutien-gorge et votre taille de bonnet en centimètres, avec les équivalences EU, US, UK et australiennes.",
  how="Comment mesurer son tour de poitrine",
  steps=["<b>Tour de dessous de poitrine :</b> placez le mètre ruban bien ajusté et à l’horizontale juste sous la poitrine. C’est votre tour de dos.",
         "<b>Tour de poitrine :</b> mesurez sans serrer à l’endroit le plus fort de la poitrine, avec un soutien-gorge non rembourré ou sans soutien-gorge.",
         "<b>Taille de bonnet :</b> faites la différence entre les deux mesures. Chaque 2,5 cm de différence correspond à un bonnet de plus. Le calculateur le fait pour vous."],
  faqh="Questions fréquentes",
  faqs=[("Comment calculer sa taille de soutien-gorge ?","Mesurez votre tour de dessous de poitrine et votre tour de poitrine, saisissez-les dans le calculateur et vous obtenez votre taille en EU, US et UK."),
        ("Quelle est la différence entre la taille EU et la taille française ?","En France, le tour de dos s’écrit 15 de plus que la taille EU : un 75C européen correspond à un 90C français. Les bonnets sont les mêmes."),
        ("Comment connaître sa taille de bonnet ?","Soustrayez le tour de dessous de poitrine du tour de poitrine. Chaque 2,5 cm de différence ajoute une lettre de bonnet : A, B, C, D, E, etc."),
        ("Qu’est-ce qu’une taille sœur ?","C’est une taille avec le même volume de bonnet sur un autre tour de dos. Un tour de dos plus petit demande un bonnet plus grand (par exemple 80C et 75D).")]),
 "de": dict(
  title="BH-Größe berechnen: Kostenloser BH-Größenrechner",
  desc="BH-Größe berechnen in einer Minute: Unterbrustumfang und Brustumfang eingeben und Körbchengröße in EU, US und UK erhalten, plus Schwestergrößen.",
  kicker="BH-Größenrechner", h1="BH-Größe berechnen",
  lede="Zwei Maße, eine Minute. Berechne deine BH-Größe und Körbchengröße in Zentimetern oder Zoll, mit EU-, US-, UK- und australischen Größen.",
  how="BH-Größe richtig messen",
  steps=["<b>Unterbrustumfang:</b> Lege das Maßband eng und waagerecht direkt unter der Brust um den Brustkorb. Das ergibt dein Unterband.",
         "<b>Brustumfang:</b> Miss locker über die vollste Stelle der Brust, in einem ungepolsterten BH oder ohne BH.",
         "<b>Körbchengröße:</b> Ziehe den Unterbrustumfang vom Brustumfang ab. Je 2,5 cm Unterschied ist eine Körbchengröße mehr. Der Rechner erledigt das für dich."],
  faqh="Häufige Fragen",
  faqs=[("Wie berechne ich meine BH-Größe?","Miss Unterbrustumfang und Brustumfang, gib beide Werte in den Rechner ein und du erhältst deine Größe in EU, US und UK. Das Unterband kommt vom Unterbrustumfang, das Körbchen aus dem Unterschied."),
        ("Wie berechne ich die Körbchengröße?","Brustumfang minus Unterbrustumfang. Je 2,5 cm Unterschied steigt das Körbchen um eine Größe: A, B, C, D, E und so weiter."),
        ("Was ist eine Schwestergröße?","Eine Größe mit gleichem Körbchenvolumen auf einem anderen Unterband. Ein Unterband kleiner heißt ein Körbchen größer, zum Beispiel 80C und 75D."),
        ("Passt die Größe bei allen Marken?","Nicht immer. Nimm das Ergebnis als Startpunkt und probiere auch deine Schwestergrößen, denn Marken und Modelle fallen unterschiedlich aus.")]),
 "it": dict(
  title="Calcolo Taglia Reggiseno: Calcolatore Gratuito",
  desc="Calcolo taglia reggiseno gratuito: inserisci sottoseno e circonferenza seno e scopri taglia e coppa in EU, US e UK, con le taglie sorelle.",
  kicker="Calcolatore reggiseno", h1="Calcolo taglia reggiseno",
  lede="Due misure, un minuto. Calcola la taglia del reggiseno e la coppa in centimetri o pollici, con le equivalenze EU, US, UK e australiane.",
  how="Come misurare la taglia del reggiseno",
  steps=["<b>Misura sottoseno:</b> avvolgi il metro aderente e dritto intorno alla cassa toracica, subito sotto il seno. È la tua fascia.",
         "<b>Circonferenza seno:</b> misura morbida nel punto più pieno del seno, con un reggiseno non imbottito o senza reggiseno.",
         "<b>Taglia coppa:</b> sottrai il sottoseno dalla circonferenza seno. Ogni 2,5 cm di differenza è una coppa in più. Il calcolatore lo fa per te."],
  faqh="Domande frequenti",
  faqs=[("Come si calcola la taglia del reggiseno?","Misura sottoseno e circonferenza seno, inseriscili nel calcolatore e ottieni la taglia in EU, US e UK. La fascia deriva dal sottoseno, la coppa dalla differenza tra le due misure."),
        ("Come capire la propria coppa?","Sottrai il sottoseno dalla circonferenza seno: ogni 2,5 cm di differenza corrisponde a una coppa (A, B, C, D, E e così via)."),
        ("Le taglie italiane sono diverse?","Molti marchi italiani usano numeri come 2, 3 o 4 per la fascia. Controlla la tabella del marchio e confronta con la taglia EU del risultato."),
        ("Cos’è una taglia sorella?","Una taglia con lo stesso volume di coppa su una fascia diversa: fascia più piccola, coppa più grande (per esempio 80C e 75D).")]),
 "pt": dict(
  title="Calculadora de Tamanho de Sutiã: Descubra o Seu",
  desc="Calculadora de tamanho de sutiã grátis: descubra seu tamanho e o tamanho do bojo em cm com duas medidas. Tamanhos EU, US, UK e tamanhos irmãos.",
  kicker="Calculadora de sutiã", h1="Calculadora de tamanho de sutiã",
  lede="Duas medidas, um minuto. Descubra o seu tamanho de sutiã (soutien) e o tamanho do bojo em centímetros ou polegadas, com equivalências EU, US, UK e Austrália.",
  how="Como medir o tamanho do sutiã",
  steps=["<b>Medida abaixo do busto:</b> passe a fita justa e na horizontal em volta das costelas, logo abaixo do busto. Essa é a sua faixa.",
         "<b>Medida do busto:</b> meça solto na parte mais cheia do busto, com um sutiã sem bojo ou sem sutiã.",
         "<b>Tamanho do bojo:</b> subtraia as duas medidas. Cada 2,5 cm de diferença é um tamanho de bojo a mais. A calculadora faz isso por você."],
  faqh="Perguntas frequentes",
  faqs=[("Como saber meu tamanho de sutiã?","Meça abaixo do busto e o busto, coloque as duas medidas na calculadora e veja seu tamanho em EU, US e UK. A faixa vem da medida abaixo do busto e o bojo da diferença entre as medidas."),
        ("Como calcular o tamanho do bojo?","Subtraia a medida abaixo do busto da medida do busto. Cada 2,5 cm de diferença equivale a um bojo: A, B, C, D, E e assim por diante."),
        ("O tamanho brasileiro é diferente?","Muitas marcas brasileiras usam números como 40, 42, 44 e 46. Confira a tabela da marca e compare com a medida abaixo do busto em cm."),
        ("O que é um tamanho irmão?","É um tamanho com o mesmo volume de bojo em outra faixa: faixa menor, bojo maior (por exemplo 80C e 75D).")]),
 "nl": dict(
  title="BH-Maat Berekenen: Gratis BH-Maat Calculator",
  desc="BH-maat berekenen in één minuut: vul je onderborstomvang en borstomvang in en zie je BH-maat en cupmaat in EU, US en UK, plus zustermaten.",
  kicker="BH-maat calculator", h1="BH-maat berekenen",
  lede="Twee maten, één minuut. Bereken je BH-maat en cupmaat in centimeters of inches, met Europese, Amerikaanse, Britse en Australische maten.",
  how="Zo meet je je BH-maat",
  steps=["<b>Onderborstomvang:</b> leg het meetlint strak en recht om je ribbenkast, net onder je borsten. Dat is je bandmaat.",
         "<b>Borstomvang:</b> meet losjes over het volste deel van je borsten, in een BH zonder vulling of zonder BH.",
         "<b>Cupmaat:</b> trek de onderborstomvang af van de borstomvang. Elke 2,5 cm verschil is één cupmaat groter. De calculator rekent het voor je uit."],
  faqh="Veelgestelde vragen",
  faqs=[("Hoe bereken ik mijn BH-maat?","Meet je onderborstomvang en borstomvang, vul ze in de calculator in en je krijgt je maat in EU, US en UK. De band komt van de onderborstomvang, de cup van het verschil."),
        ("Hoe bereken ik mijn cupmaat?","Borstomvang min onderborstomvang. Elke 2,5 cm verschil is één cup hoger: A, B, C, D, E enzovoort."),
        ("Wat is een zustermaat?","Een maat met hetzelfde cupvolume op een andere band. Een band kleiner betekent een cup groter, bijvoorbeeld 80C en 75D."),
        ("Is de maat bij elk merk hetzelfde?","Niet altijd. Gebruik de uitkomst als startpunt en probeer ook je zustermaten, want merken en modellen vallen verschillend.")]),
 "pl": dict(
  title="Kalkulator Rozmiaru Biustonosza: Dobierz Rozmiar",
  desc="Darmowy kalkulator rozmiaru biustonosza: wpisz obwód pod biustem i obwód biustu, a poznasz rozmiar i miseczkę w EU, US i UK oraz rozmiary siostrzane.",
  kicker="Kalkulator biustonosza", h1="Kalkulator rozmiaru biustonosza",
  lede="Dwa pomiary, jedna minuta. Dobierz rozmiar biustonosza i miseczki w centymetrach lub calach, z przeliczeniem na rozmiary EU, US, UK i australijskie.",
  how="Jak zmierzyć rozmiar stanika",
  steps=["<b>Obwód pod biustem:</b> owiń taśmę ciasno i poziomo wokół klatki piersiowej, tuż pod biustem. To twój obwód pasa.",
         "<b>Obwód biustu:</b> zmierz luźno w najpełniejszym miejscu biustu, w biustonoszu bez usztywnienia lub bez biustonosza.",
         "<b>Rozmiar miseczki:</b> odejmij obwód pod biustem od obwodu biustu. Każde 2,5 cm różnicy to jedna miseczka więcej. Kalkulator zrobi to za ciebie."],
  faqh="Najczęstsze pytania",
  faqs=[("Jak dobrać rozmiar biustonosza?","Zmierz obwód pod biustem i obwód biustu, wpisz je do kalkulatora i otrzymasz rozmiar w EU, US i UK. Obwód pasa wynika z pomiaru pod biustem, a miseczka z różnicy."),
        ("Jak obliczyć rozmiar miseczki?","Odejmij obwód pod biustem od obwodu biustu. Każde 2,5 cm różnicy to kolejna miseczka: A, B, C, D, E i tak dalej."),
        ("Co to jest rozmiar siostrzany?","To rozmiar z tą samą pojemnością miseczki na innym obwodzie. Mniejszy obwód oznacza większą miseczkę, na przykład 80C i 75D."),
        ("Czy rozmiar jest taki sam w każdej marce?","Nie zawsze. Traktuj wynik jako punkt wyjścia i przymierz też rozmiary siostrzane, bo marki i fasony różnią się krojem.")]),
 "sv": dict(
  title="BH-Storlek Kalkylator: Räkna Ut Din BH-Storlek",
  desc="Gratis BH-storlek kalkylator: ange underbystmått och bystmått och räkna ut din BH-storlek och kupstorlek i EU, US och UK, plus systerstorlekar.",
  kicker="BH-kalkylator", h1="Räkna ut din BH-storlek",
  lede="Två mått, en minut. Räkna ut din BH-storlek och kupstorlek i centimeter eller tum, med europeiska, amerikanska, brittiska och australiska storlekar.",
  how="Så mäter du din BH-storlek",
  steps=["<b>Underbystmått:</b> lägg måttbandet tätt och rakt runt bröstkorgen precis under bysten. Det är ditt bandmått.",
         "<b>Bystmått:</b> mät löst runt den fylligaste delen av bysten, i en ovadderad BH eller utan BH.",
         "<b>Kupstorlek:</b> dra av underbystmåttet från bystmåttet. Varje 2,5 cm skillnad är en kupstorlek till. Kalkylatorn räknar ut det åt dig."],
  faqh="Vanliga frågor",
  faqs=[("Hur räknar jag ut min BH-storlek?","Mät underbyst och byst, skriv in måtten i kalkylatorn och få din storlek i EU, US och UK. Bandet kommer från underbystmåttet och kupan från skillnaden."),
        ("Hur räknar jag ut kupstorlek?","Bystmått minus underbystmått. Varje 2,5 cm skillnad är en kupa större: A, B, C, D, E och så vidare."),
        ("Vad är en systerstorlek?","En storlek med samma kupvolym på ett annat band. Ett mindre band betyder en större kupa, till exempel 80C och 75D."),
        ("Är storleken samma hos alla märken?","Inte alltid. Se resultatet som en startpunkt och prova även dina systerstorlekar, eftersom märken och modeller sitter olika.")]),
}

NAMES = [("en","English"),("es","Español"),("fr","Français"),("de","Deutsch"),("it","Italiano"),("pt","Português"),("nl","Nederlands"),("pl","Polski"),("sv","Svenska")]
EN_PATH = {"calc":"index.html","chart":"bra-size-chart.html","conv":"bra-size-converter.html","sister":"sister-size-calculator.html","measure":"blog/how-to-measure-bra-size.html"}
def lpath(lang, key):
    if lang == "en": return EN_PATH[key]
    return f"{lang}/index.html" if key == "calc" else f"{lang}/{L[lang]['slugs'][key]}.html"

def lang_links(lang, key):
    return ('<nav class="vv-related" aria-label="Languages"><div>' +
            ''.join(f'<a href="{{P}}{lpath(l,key)}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in NAMES if l != lang) + '</div></nav>')

def more(lang, key):
    d = L[lang]; keys = [k for k in ("calc","chart","conv","sister","measure") if k != key]
    names = dict(zip(("calc","chart","conv","sister","measure"), d["nav"]))
    return f'<aside class="vv-related"><h2>{d["more"]}</h2><div>' + ''.join(f'<a href="{{P}}{lpath(lang,k)}">{names[k]} &rarr;</a>' for k in keys) + '</div></aside>'

def cta(lang):
    d = L[lang]
    return f'<div class="cta"><div><h2>{d["cta"]}</h2></div><a class="btn" href="{{P}}{lpath(lang,"calc")}">{d["ctaBtn"]}</a></div>'

# hreflang groups + translated navigation: set at import time, before the English pages are built
for _key in EN_PATH:
    if _key != "calc": lib.HREFLANG_GROUPS.append({l: lpath(l, _key) for l, _ in NAMES})
for _l in L:
    lib.NAV_LANG[_l] = [(lpath(_l,k), L[_l]["nav"][i], k) for i, k in enumerate(("calc","chart","conv","sister","measure"))] + [("index.html","English","en")]

def build_i18n():

    for lang, d in P.items():
        path = f"{lang}/index.html"
        steps = ''.join(f'<li>{s}</li>' for s in d["steps"])
        body = (hero(d["kicker"], d["h1"], d["lede"]) +
                f'<main><section class="vv-calc"><div class="vv-grid">{tr_widget(lang)}'
                f'<div class="vv-pane"><h2>{d["how"]}</h2><ol class="vv-steps">{steps}</ol></div></div></section>'
                f'{faq_html(d["faqs"], d["faqh"])}{more(lang,"calc")}{lang_links(lang,"calc")}</main>')
        page(path, d["title"], d["desc"], body, "calc",
             [app_schema(path, d["h1"], d["desc"]) | {"inLanguage": lang}, faq_schema(d["faqs"])], 0.8, lang=lang)

    for lang, d in L.items():
        th = d["th"]; f = d["faqh"]
        # ---- size chart ----
        c = d["chart"]
        band_rows = ''.join(f'<tr><td>{round((b-1)*2.54)}–{round(b*2.54)} cm / {b-1}–{b}"</td><td>{band_out("EU",b)}</td><td>{b}</td><td>{b}</td><td>{band_out("AU",b)}</td></tr>' for b in range(28,54,2))
        cup_rows = ''.join(f'<tr><td>{round(x*2.54,1):g} cm / {x}"</td><td>{CUPS["EU"][x]}</td><td>{CUPS["US"][x]}</td><td>{CUPS["UK"][x]}</td></tr>' for x in range(0,14))
        body = hero(d["nav"][1], c["h1"], c["lede"]) + f'''<div class="prose">
<h2>{c["bandH"]}</h2><p>{c["bandP"]}</p>
<div class="tbl"><table class="chart"><thead><tr><th>{th["under"]}</th><th>EU</th><th>US</th><th>UK</th><th>AU / NZ</th></tr></thead><tbody>{band_rows}</tbody></table></div>
<h2>{c["cupH"]}</h2><p>{c["cupP"]}</p>
<div class="tbl"><table class="chart"><thead><tr><th>{th["diff"]}</th><th>EU</th><th>US</th><th>UK / AU</th></tr></thead><tbody>{cup_rows}</tbody></table></div>
{cta(lang)}</div>{faq_html(c["faqs"], f)}{more(lang,"chart")}{lang_links(lang,"chart")}'''
        p_ = lpath(lang,"chart")
        page(p_, c["title"], c["desc"], body, "chart", [faq_schema(c["faqs"])], 0.7, lang=lang)

        # ---- converter ----
        c = d["conv"]
        hdr = '<tr>' + ''.join(f'<th>{SHORT[x]}</th>' for x in ("EU","US","UK","AU")) + '</tr>'
        rows = ''.join('<tr>' + ''.join(f'<td>{size(x,34,dd)}</td>' for x in ("EU","US","UK","AU")) + '</tr>' for dd in range(1,8))
        body = hero(d["nav"][2], c["h1"], c["lede"]) + f'''<div class="grid2">{tr_html(lang, picker_html("convert", c["wTitle"], c["wSub"]))}
<div class="prose" style="padding:0"><h2 style="margin-top:0">{c["howH"]}</h2><ul>{''.join(f"<li>{x}</li>" for x in c["bullets"])}</ul>
<div class="tbl"><table class="chart"><thead>{hdr}</thead><tbody>{rows}</tbody></table></div></div></div>
{faq_html(c["faqs"], f)}{more(lang,"conv")}{lang_links(lang,"conv")}'''
        p_ = lpath(lang,"conv")
        page(p_, c["title"], c["desc"], body, "conv", [app_schema(p_, c["h1"], c["desc"]) | {"inLanguage": lang}, faq_schema(c["faqs"])], 0.7, lang=lang)

        # ---- sister sizes ----
        c = d["sister"]
        rows = ''.join('<tr>' + ''.join(f'<td>{size("EU",b,dd) or "–"}</td>' for b,dd in ((base-4,i+2),(base-2,i+1),(base,i),(base+2,i-1),(base+4,i-2))) + '</tr>' for base,i in ((34,1),(34,2),(34,3),(34,4),(34,5),(36,3),(36,4),(38,4)))
        body = hero(d["nav"][3], c["h1"], c["lede"]) + f'''<div class="grid2">{tr_html(lang, picker_html("sister", c["wTitle"], c["wSub"]))}
<div class="prose" style="padding:0"><h2 style="margin-top:0">{c["chartH"]}</h2><p>{c["chartP"]}</p>
<div class="tbl"><table class="chart"><thead><tr><th>{th["m2"]}</th><th>{th["m1"]}</th><th>{th["yours"]}</th><th>{th["p1"]}</th><th>{th["p2"]}</th></tr></thead><tbody>{rows}</tbody></table></div></div></div>
{faq_html(c["faqs"], f)}{more(lang,"sister")}{lang_links(lang,"sister")}'''
        p_ = lpath(lang,"sister")
        page(p_, c["title"], c["desc"], body, "sister", [app_schema(p_, c["h1"], c["desc"]) | {"inLanguage": lang}, faq_schema(c["faqs"])], 0.7, lang=lang)

        # ---- how to measure ----
        c = d["measure"]
        cup_rows = ''.join(f'<tr><td>{round(x*2.54,1):g} cm</td><td>{CUPS["EU"][x]}</td></tr>' for x in range(0,8))
        body = hero(d["nav"][4], c["h1"], c["lede"]) + f'''<article class="prose">
<h2>{c["needH"]}</h2><ul>{''.join(f"<li>{x}</li>" for x in c["need"])}</ul>
{''.join(f"<h2>{h}</h2><p>{t_}</p>" for h,t_ in c["steps"])}
<div class="tbl"><table class="chart"><thead><tr><th>{th["diff"]}</th><th>EU</th></tr></thead><tbody>{cup_rows}</tbody></table></div>
<h2>{c["tipsH"]}</h2><ul>{''.join(f"<li>{x}</li>" for x in c["tips"])}</ul>
{cta(lang)}</article>{faq_html(c["faqs"], f)}{more(lang,"measure")}{lang_links(lang,"measure")}'''
        p_ = lpath(lang,"measure")
        page(p_, c["title"], c["desc"], body, "measure",
             [{"@context":"https://schema.org","@type":"HowTo","name":c["h1"],"inLanguage":lang,"step":[{"@type":"HowToStep","name":h,"text":t_} for h,t_ in c["steps"]]}, faq_schema(c["faqs"])], 0.7, "article", lang=lang)
