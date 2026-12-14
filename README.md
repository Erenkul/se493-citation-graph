# SE493 Grup 16: Atıf Grafiği (Citation Graph)

**Grafiği tarayıcıda aç: https://erenkul.github.io/se493-citation-graph/**

Literatür taramamızdaki (enfeksiyon hastalıklarının yayılımının modellenmesi ve simülasyonu, 2020–2026)
144 makalenin kimlere atıf yaptığını gösteren grafik. Makalelerimizin hangi temel çalışmalara dayandığını
ve birbirine nasıl bağlandığını gösteriyor; rapordaki RQ1 tartışmasını desteklemek için hazırlandı.

![Atıf grafiği: en az iki makalemizin atıf yaptığı kaynaklar](report/citation_graph_shared_refs.png)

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
| Renkli nokta | İncelediğimiz 144 makaleden biri (`Group16_Cited_References.json` içindeki anahtarlar). Renk, makalenin yöntemi. |
| Gri, yarı saydam nokta | Makalelerimizin kaynakçasında geçen, ama bizim listemizde olmayan bir çalışma. |
| Noktanın büyüklüğü | Bizim makalelerimizden kaçının o çalışmaya atıf yaptığı. Büyük nokta = çok atıf. |
| Çizgi (ok) | Atıf yapan makaleden atıf yapılan çalışmaya doğru. Çizgi rengi atıf yapan makalenin rengi. |

| Renk | Yöntem | Makale sayısı |
|---|---|---|
| Yeşil | ABM / IBM (ajan tabanlı, birey tabanlı, çok ajanlı) | 111 |
| Pembe | Digital Twin (dijital ikiz) | 10 |
| Mor | Network-based (ağ tabanlı) | 10 |
| Beyaz | Review / Survey (derleme) | 6 |
| Mavi | ML / AI | 4 |
| Turkuaz | SIR family | 2 |
| Sarı | Compartmental (diğer kompartman modelleri) | 1 |

ABM'nin baskın olması beklenen bir sonuç: arama sorgularımız ajan tabanlı ve mekânsal modellere odaklıydı.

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

## Ne yapıldı

1. **Veri okundu.** `Group16_Cited_References.json` dosyasında her anahtar bir makalemiz ("Başlık | DOI"),
   değeri o makalenin kaynakça listesi. Excel dosyamızdan (`Group16_Literature_Review(2).xlsx`)
   yıl, anahtar kelimeler ve RQ1 notu alındı.
2. **Eşleştirme yapıldı.** Her kaynak önce DOI'ye göre, DOI tutmazsa başlığa göre aranıyor
   (büyük/küçük harf ve noktalama farkları yok sayılıyor).
   - Kaynak bizim makalelerimizden biriyse yeni nokta açılmıyor; ok o renkli makaleye bağlanıyor.
     Böylece makalelerimizin birbirine yaptığı 85 atıf görünüyor.
   - Birden fazla makalenin atıf yaptığı ortak bir kaynak tek bir gri nokta oluyor.
   - Bir makalenin kendine yaptığı atıflar (3 tane) çıkarıldı.
3. **Yöntem renkleri atandı.** JSON'da yöntem bilgisi yok. Her makalenin başlığı ve anahtar kelimeleri,
   sonra Excel'deki RQ1 notu, anahtar kelime kurallarıyla tarandı
   (ör. "agent-based", "multi-agent" → ABM; "digital twin" → Digital Twin). İlk eşleşen kural kazanıyor.
   Altı makale elle düzeltildi (`methodology_overrides.csv`).
   Her makalenin hangi sınıfa neden girdiği `methodology_assigned.csv` dosyasında.
4. **Grafik çizildi.** `index.html`, D3.js kütüphanesiyle yerleşimi tarayıcıda hesaplayıp çiziyor.
   Yerleşim her açılışta aynı çıkıyor.
5. **Rapor resimleri alındı.** `report/` klasöründe, 4800×3200 piksel.

## Sayılar

- İncelenen makale (renkli nokta): **144**. Bunlardan birinin kaynakçasına erişilemedi
  ("Epidemic spreading on mixing group with face-to-face interaction"); grafikte kesik çizgili halkayla gösteriliyor.
- Farklı dış kaynak (gri nokta): **3.752**. Bunlardan **545**'ine en az iki makalemiz atıf yapmış.
- Atıf (ok): **5.149**. Bunların **85**'i makalelerimizin birbirine yaptığı atıflar.

En çok atıf alan 10 kaynak (parantez içinde kaç makalemizin atıf yaptığı):

1. Covasim: An agent-based model of COVID-19 dynamics and interventions (41)
2. A contribution to the mathematical theory of epidemics (Kermack–McKendrick, 1927) (34)
3. Modelling disease outbreaks in realistic urban social networks (20)
4. An agent-based model to evaluate the COVID-19 transmission risks in facilities (19)
5. COVID-ABS: An agent-based model of COVID-19 epidemic… (19)
6. OpenABM-Covid19: An agent-based model for non-pharmaceutical interventions… (18)
7. The effect of travel restrictions on the spread of the 2019 novel coronavirus (COVID-19) outbreak (17)
8. A stochastic agent-based model of the SARS-CoV-2 epidemic in France (16)
9. Modelling transmission and control of the COVID-19 pandemic in Australia (16)
10. Epidemic processes in complex networks (15)

Kendi listemizde en çok atıf alanlar: COMOKIT (7), Revealing COVID-19 transmission in Australia (6),
Predicting the effects of COVID-19 related interventions in urban settings (5),
Modeling and analysis of different scenarios… modified multi-agent systems (5),
COVID-19 and SARS-CoV-2. Modeling the present, looking at the future (5).

Tam liste: [`summary.md`](summary.md).

## Dosyalar

| Dosya | Ne işe yarar |
|---|---|
| `index.html` | Etkileşimli grafik. |
| `data.js`, `graph.json` | Grafiğin verisi (noktalar ve oklar); `data.js` sayfanın kullandığı, `graph.json` aynısının düz hali. |
| `lib/d3.v7.min.js` | D3.js kütüphanesi (ISC lisansı), internetsiz çalışsın diye klasörde. |
| `build_graph.py` | Veriyi JSON ve Excel'den üreten betik. |
| `methodology_assigned.csv` | Her makalenin yöntemi ve neden o yönteme atandığı. |
| `methodology_overrides.csv` | Elle yöntem düzeltmeleri. |
| `summary.md` | Sayılar ve en çok atıf alanlar listesi. |
| `report/citation_graph_shared_refs.png` | Rapor için önerilen resim: yalnız en az iki makalemizin atıf yaptığı kaynaklar. |
| `report/citation_graph_all.png` | Tüm kaynaklarla resim. |

## Değişiklik yapmak

- **Bir makalenin rengi yanlışsa:** `methodology_overrides.csv` dosyasına `doi,yöntem` satırı ekle
  (yöntem adları dosyanın başında yazıyor), sonra betiği çalıştır.
- **Betiği çalıştırmak:** `build_graph.py`, `Group16_Cited_References.json` ve
  `Group16_Literature_Review(2).xlsx` dosyalarını bir üst klasörde arar; bu iki dosya repoda değil,
  SE493 klasörümüzde.
  ```
  pip install openpyxl
  python build_graph.py
  ```
- **Rapor resmini yeniden almak:** tarayıcıda `index.html?export=1&min=2` adresini aç ve ekran görüntüsü al
  (`min=1` tüm kaynaklar demek). Chrome ile tek komutta:
  ```
  chrome --headless=new --force-device-scale-factor=2 --window-size=2400,1600 --virtual-time-budget=60000 --screenshot=graf.png "https://erenkul.github.io/se493-citation-graph/?export=1&min=2"
  ```

## Sınırlar

- Yöntem renkleri anahtar kelime kurallarıyla atandı. Bir makale birden çok yöntem kullanıyorsa
  (ör. ajan tabanlı bir SEIR modeli) ilk eşleşen kural kazanıyor; yanlış görülen olursa düzeltme dosyasına eklenebilir.
- Grafik yalnız JSON'daki kaynakçalara dayanıyor; kaynakçası eksik çekilmiş bir makalenin atıfları da eksik görünür.
- Başlık eşleştirmesi yalnız yeterince uzun başlıklarda yapılıyor (kısa, genel başlıklar yanlışlıkla birleşmesin diye).
  DOI'si farklı yazılmış ve başlığı çok kısa olan aynı kaynak iki ayrı nokta olarak kalabilir.

Not: Bu grafik için graphify kullanılmadı. Graphify belgelerden yapay zekâyla kavram ilişkisi tahmin eden bir araç;
bizim verimizde atıf ilişkileri zaten açıkça yazılı olduğu için doğrudan okunup çizildi.
