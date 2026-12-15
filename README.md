# SE493 Grup 16: Atıf Grafiği (Citation Graph)

**Grafiği tarayıcıda aç: https://erenkul.github.io/se493-citation-graph/**

Literatür taramamızdaki (enfeksiyon hastalıklarının yayılımının modellenmesi ve simülasyonu, 2020–2026)
143 makalenin kimlere atıf yaptığını gösteren grafik. Makalelerimizin hangi temel çalışmalara dayandığını
ve birbirine nasıl bağlandığını gösteriyor; rapordaki RQ1 tartışmasını desteklemek için hazırlandı.

![Atıf grafiği: en az iki makalemizin atıf yaptığı kaynaklar, yaklaşıma göre renkli](report/citation_graph_shared_refs.png)

## Ekip

Atılım Üniversitesi, Yazılım Mühendisliği Bölümü, SE493 dersi, Grup 16. Çalışmamız:
*A Systematic Mapping Study of Computational Approaches to Infectious Disease Spread Modeling and Simulation*.

- Ayşe Kiday
- Alp Eren Kul
- Ece İzmir
- Yaman Kemal Durukan
- Yiğit Şevki Kaplan
- Zeynep Ünal

Literatür taraması, makalelerin seçimi ve kaynakçaların toplanması ekipçe yapıldı. Atıf grafiği fikri ve
kuralları (renkli/gri noktalar, büyüklük, DOI ve başlıkla eşleştirme) Zeynep Ünal'ın önerisi.

## Grafik nasıl okunur

| Öğe | Anlamı |
|---|---|
| Renkli nokta | İncelediğimiz 143 makaleden biri (`Group16_Eligible_References_DOI_only_title_DOI_pairs.json` içindeki anahtarlar). Renk, seçilen sınıflandırma (aşağıda). |
| Gri, yarı saydam nokta | Makalelerimizin kaynakçasında geçen, ama bizim listemizde olmayan bir çalışma. |
| Noktanın büyüklüğü | Bizim makalelerimizden kaçının o çalışmaya atıf yaptığı. Büyük nokta = çok atıf. |
| Çizgi (ok) | Atıf yapan makaleden atıf yapılan çalışmaya doğru. Çizgi rengi atıf yapan makalenin rengi. |

Sol üstteki **Colour by** kutusundan iki renklendirme seçilebilir. İkisi de ekibin yöntem sınıflandırmasından
(`Literature method classification - Methods.csv`) geliyor. Bir makale birden fazla yöntem ailesinde olabilir
(ör. hem ajan tabanlı, hem ağ tabanlı, hem SEIR); bir noktaya tıklayınca ayrıntı panelinde tüm aileleri ve
alt yöntemleri yazıyor.

**1. Modelling approach (ana yaklaşım)**

Nokta tek renk olabildiği için makale, şu sırayla ilk girdiği ailenin rengini alıyor: Reviews, Digital twin,
Individual-level (ABM / IBM), Network, Compartmental, diğerleri.

| Renk | Aile | Bu renkte | Ailedeki tüm makaleler |
|---|---|---|---|
| Yeşil | Individual-level (ABM / IBM): ajan tabanlı, birey tabanlı, mikrosimülasyon | 112 | 124 |
| Pembe | Digital twin (dijital ikiz) | 12 | 12 |
| Beyaz | Reviews (derleme) | 10 | 10 |
| Mor | Network (ağ tabanlı) | 5 | 52 |
| Mavi | Machine learning & AI | 3 | 11 |
| Sarı | Compartmental (SIR family) | 1 | 56 |

Diğer aileler hiçbir makalenin ana rengi değil, hep yukarıdakilerle birlikte kullanılıyor:
Other approaches 23, Statistical & stochastic 13, Optimisation & control 6, Cellular automata 3, Metapopulation 2.

ABM'nin baskın olması beklenen bir sonuç: arama sorgularımız ajan tabanlı ve mekânsal modellere odaklıydı.

**2. Epidemic model (hastalık modeli)**

Ekip sınıflandırmasındaki Compartmental ailesinin alt yöntemlerinden: yapıda E (exposed) aşaması varsa SEIR ailesi,
yoksa SIR ailesi. Hem SIR hem SEIR kullanan makale SEIR sayılıyor.

| Renk | Hastalık modeli | Makale sayısı |
|---|---|---|
| Turuncu | SEIR ailesi (SEIR, SEIR-extended, SEIRS, SEIRD, SEIRV, SEIAR, SECIR, SEIRDB, SLEIR…) | 36 |
| Turkuaz | SIR ailesi (SI, SIS, SIR, SIRS, SIRD, SICARS) | 16 |
| Sarı | Kompartmanlı, ama yapının adı tabloda yok | 4 |
| Beyaz | Kompartmanlı model yok | 87 |

## Nasıl kullanılır

Yukarıdaki adresi aç; ya da repoyu indirip (**Code** → **Download ZIP**) `index.html` dosyasına çift tıkla,
o zaman internet de gerekmez.

- Fareyle sürükle: kaydır. Tekerlek: yakınlaş.
- Bir noktanın üstüne gel: adı, yöntemi, kaç makalemizin atıf yaptığı.
- Bir noktaya tıkla: sağda ayrıntı paneli açılır; ona kimlerin atıf yaptığı ve onun kime atıf yaptığı listelenir.
  Listedeki bir makaleye tıklayınca grafik oraya gider. `Esc` kapatır.
- Arama kutusu: başlık ya da DOI ile arar (ör. `covasim`).
- Sürgü: az atıf alan gri noktaları gizler. 2 yapınca grafik sadeleşir.
- Sağ alttaki renk listesi: bir yönteme tıklayınca o renk gizlenir.
- **PNG** düğmesi: ekrandaki görüntüyü resim olarak indirir.

**Telefonda:** iki parmakla yakınlaş, tek parmakla kaydır, bir noktaya dokun. Ayrıntılar alttan açılan panelde,
× ile kapanır. Renk seçimi, sürgü ve düğmeler üstteki **Filters** düğmesinin, renk listesi alttaki **Legend**
düğmesinin arkasında. Telefonda grafik, en az iki makalemizin atıf yaptığı kaynaklarla (daha sade) açılır.

**Bir makaleye link vermek:** adresin sonuna `?focus=` ve DOI ekle; sayfa o makale seçili açılır. Örnek:
https://erenkul.github.io/se493-citation-graph/?focus=10.1371/journal.pcbi.1009149

## Ne yapıldı

1. **Veri okundu.** `Group16_Eligible_References_DOI_only_title_DOI_pairs.json` dosyasında her anahtar bir makalemiz
   ("Başlık | DOI"), değeri o makalenin kaynaklarından DOI'si olanlar. Anahtarlar tablodaki satır sırasında
   (1. anahtar = 2. satır, son anahtar = 144. satır). Tablonun 145–188. satırları dahil değil; önceki sürümdeki
   "Optimized explainable AI and digital twin for patient flow improvement in ICU…" bu yüzden çıktı.
   Yıllar Excel dosyamızdan (`Group16_Literature_Review(2).xlsx`), o yoksa önceki `graph.json`'dan alınıyor.
2. **Eşleştirme yapıldı.** Her kaynak önce DOI'ye göre, DOI tutmazsa başlığa göre aranıyor
   (büyük/küçük harf ve noktalama farkları yok sayılıyor).
   - Kaynak bizim makalelerimizden biriyse yeni nokta açılmıyor; ok o renkli makaleye bağlanıyor.
     Böylece makalelerimizin birbirine yaptığı 86 atıf görünüyor.
   - Birden fazla makalenin atıf yaptığı ortak bir kaynak tek bir gri nokta oluyor.
   - Bir makalenin kendine yaptığı atıflar (3 tane) çıkarıldı.
3. **Renkler ekibin sınıflandırmasından alındı.** `Literature method classification - Methods.csv` her alt yöntem için
   onu kullanan tablo satırlarını listeliyor; betik satır numarasını JSON'daki sıraya göre makaleye bağlıyor.
   Betik, CSV'deki her satırın makale sayısının listeyle tuttuğunu ve toplam makale sayısının (143) JSON'la aynı
   olduğunu kontrol ediyor; tutmazsa durur. Önceki sürümde renkler anahtar kelime kurallarıyla tahmin ediliyordu.
   Her makalenin satır numarası, aileleri, alt yöntemleri, ana rengi ve hastalık modeli `methodology_assigned.csv` dosyasında.
4. **Grafik çizildi.** Noktaların yeri D3.js'in kuvvet yerleşimiyle bir kez hesaplanıp (`layout.js`) veriye yazıldı;
   `index.html` açılışta hesap yapmadan doğrudan çiziyor. Çizgiler ve noktalar renklerine göre toplu çiziliyor.
   Ölçüm: açılış ~25 saniyeden ~0,8 saniyeye, her yeniden çizim 37 ms'den 8 ms'ye indi.
5. **Rapor resimleri alındı.** `report/` klasöründe, 4800×3200 piksel.

## Sayılar

- İncelenen makale (renkli nokta): **143**. Bunlardan birinin ("Covid-19 Superspreading Events Network Analysis
  from Agent-Based Model with Mobility Restriction") kaynakçasındaki hiçbir kaynağın DOI'si yok; grafikte ondan
  çıkan ok yok ve kesik çizgili halkayla gösteriliyor.
- Farklı dış kaynak (gri nokta): **3.642**. Bunlardan **530**'una en az iki makalemiz atıf yapmış.
- Atıf (ok): **5.030**. Bunların **86**'sı makalelerimizin birbirine yaptığı atıflar.

En çok atıf alan 10 kaynak (parantez içinde kaç makalemizin atıf yaptığı):

1. Covasim: An agent-based model of COVID-19 dynamics and interventions (42)
2. A contribution to the mathematical theory of epidemics (Kermack–McKendrick, 1927) (33)
3. Modelling disease outbreaks in realistic urban social networks (20)
4. An agent-based model to evaluate the COVID-19 transmission risks in facilities (19)
5. COVID-ABS: An agent-based model of COVID-19 epidemic… (19)
6. OpenABM-Covid19: An agent-based model for non-pharmaceutical interventions… (18)
7. Modelling transmission and control of the COVID-19 pandemic in Australia (17)
8. A stochastic agent-based model of the SARS-CoV-2 epidemic in France (16)
9. The effect of travel restrictions on the spread of the 2019 novel coronavirus (COVID-19) outbreak (16)
10. Epidemic processes in complex networks (15)

Kendi listemizde en çok atıf alanlar: COMOKIT (7), Revealing COVID-19 transmission in Australia (6),
Predicting the effects of COVID-19 related interventions in urban settings (5),
Modeling and analysis of different scenarios… modified multi-agent systems (5),
COVID-19 and SARS-CoV-2. Modeling the present, looking at the future (5),
Scalable Epidemiological Workflows to Support COVID-19 Planning and Response (5).

Tam liste: [`summary.md`](summary.md).

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| `index.html` | Etkileşimli grafik. |
| `data.js`, `graph.json` | Grafiğin verisi (noktalar ve oklar); `data.js` sayfanın kullandığı, `graph.json` aynısının düz hali. |
| `lib/d3.v7.min.js` | D3.js kütüphanesi (ISC lisansı), internetsiz çalışsın diye klasörde. |
| `build_graph.py` | Veriyi JSON ve Excel'den üreten betik. |
| `layout.js`, `lib/layout-core.js` | Noktaların yerini bir kez hesaplayıp `data.js`'e yazan Node betiği ve sayfayla ortak yerleşim ayarları. |
| `Group16_Eligible_References_DOI_only_title_DOI_pairs.json` | Girdi: makalelerimiz ve DOI'si olan kaynakları. |
| `Literature method classification - Methods.csv` | Girdi: ekibin yöntem sınıflandırması (tablonun Methods sekmesi). |
| `methodology_assigned.csv` | Her makalenin satır numarası, yöntem aileleri, ana rengi ve hastalık modeli. |
| `summary.md` | Sayılar ve en çok atıf alanlar listesi. |
| `report/citation_graph_shared_refs.png` | Rapor için önerilen resim: yalnız en az iki makalemizin atıf yaptığı kaynaklar, yaklaşıma göre renkli. |
| `report/citation_graph_shared_refs_epidemic_model.png` | Aynı resim, hastalık modeline (SIR/SEIR) göre renkli. |
| `report/citation_graph_all.png` | Tüm kaynaklarla resim. |

## Değişiklik yapmak

- **Bir makalenin rengi yanlışsa:** ekibin sınıflandırma tablosunda (Methods sekmesi) düzelt, sekmeyi CSV olarak
  indirip `Literature method classification - Methods.csv` dosyasının yerine koy, sonra betiği çalıştır.
- **Betiği çalıştırmak:** `build_graph.py` iki girdiyi de bu klasörde arar. Excel dosyası
  (`Group16_Literature_Review(2).xlsx`, bir üst klasörde) yalnız yıllar için; yoksa önceki yıllar korunur.
  ```
  python build_graph.py
  ```
  Betik sonunda `node layout.js`'i kendisi çalıştırır (Node.js kurulu olmalı). Node yoksa sayfa yine çalışır,
  ama yerleşimi her açılışta kendisi hesapladığı için yavaş açılır.
- **Rapor resmini yeniden almak:** tarayıcıda `index.html?export=1&min=2` adresini aç ve ekran görüntüsü al
  (`min=1` tüm kaynaklar demek; `&color=model` eklersen hastalık modeline göre renklenir). Chrome ile tek komutta:
  ```
  chrome --headless=new --force-device-scale-factor=2 --window-size=2400,1600 --virtual-time-budget=60000 --screenshot=graf.png "https://erenkul.github.io/se493-citation-graph/?export=1&min=2"
  ```

## Sınırlar

- Bir nokta tek renk: birden fazla aileye giren makale (ör. hem ağ hem ajan tabanlı) sıradaki ilk ailenin rengini
  alır. Tüm aileler ayrıntı panelinde ve `methodology_assigned.csv` dosyasında.
- CSV satır numaraları JSON'daki sıraya göre makalelere bağlanıyor. JSON'un sırası tablodan farklı olursa renkler
  kayar; betik yalnız makale sayısını kontrol edebiliyor.
- Yalnız DOI'si olan kaynaklar var; DOI'siz kaynaklar (kitaplar, raporlar, bazı eski makaleler) grafikte yok.
- Grafik yalnız JSON'daki kaynakçalara dayanıyor; kaynakçası eksik çekilmiş bir makalenin atıfları da eksik görünür.
- Başlık eşleştirmesi yalnız yeterince uzun başlıklarda yapılıyor (kısa, genel başlıklar yanlışlıkla birleşmesin diye).
  DOI'si farklı yazılmış ve başlığı çok kısa olan aynı kaynak iki ayrı nokta olarak kalabilir.

Not: Bu grafik için graphify kullanılmadı. Graphify belgelerden yapay zekâyla kavram ilişkisi tahmin eden bir araç;
bizim verimizde atıf ilişkileri zaten açıkça yazılı olduğu için doğrudan okunup çizildi.
