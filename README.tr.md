<div align="center">

[ **English** ](README.md) &nbsp;•&nbsp; [ **Türkçe** ](README.tr.md) &nbsp;•&nbsp; [ **Deutsch** ](README.de.md) &nbsp;•&nbsp; [ **Español** ](README.es.md) &nbsp;•&nbsp; [ **Português (BR)** ](README.pt_BR.md) &nbsp;•&nbsp; [ **Français** ](README.fr.md)

<br/>

<img src="assets/sourcedock_128.png" width="96" alt="SourceDock Logosu" />

# SourceDock

**Linux için yerel GTK 3 masaüstü uygulama ve paket yöneticisi.**

[![SourceDock CI](https://github.com/aliafacan/SourceDock/actions/workflows/ci.yml/badge.svg)](https://github.com/aliafacan/SourceDock/actions)
[![Lisans: GPL-3.0](https://img.shields.io/badge/Lisans-GPLv3-blue.svg)](LICENSE)
[![Platform: Linux](https://img.shields.io/badge/Platform-Linux-lightgrey.svg)](docs/COMPATIBILITY.md)

</div>

---

SourceDock; Python ve GTK 3 ile geliştirilmiş modern, modüler ve dağıtımdan bağımsız bir Linux masaüstü yazılım yönetim aracıdır. Sistem paketleri, Flatpak'ler, Snap'ler ve yerel paketler için masaüstü akıcılığından ve sistem güvenliğinden ödün vermeden tek noktadan arama, inceleme, güncelleme ve kaldırma arayüzü sunar.

## 2.1.0 ile gelenler

- **Canlı toplu güncelleme takibi:** Her uygulama gerçek durumuyla görünür; tek uygulamanın veya tüm işlemin ayrıntıları açılabilir ve envanter yenilendikten sonra yalnızca hâlâ güncellemesi olan başarısızlar yeniden denenebilir.
- **Kalıcı ve okunabilir sütunlar:** Yüklü Uygulamalar sütun genişlikleri dil bağımsız saklanır; kırpılmış değerler fareyle üzerine gelince tam gösterilir.
- **Güvenilir Snap tarihleri ve kısayol temizliği:** Yerel snapd kayıtları kullanılır; kaldırma sonrası geçersiz kullanıcı menü girdileri incelenir.

![Toplu güncelleme — başarılı akış, açık tema](docs/screenshots/v2.1.0/bulk-update-progress-success-light.png)
![Toplu güncelleme — başarılı akış, koyu tema](docs/screenshots/v2.1.0/bulk-update-progress-success-dark.png)
![Toplu güncelleme — kısmi hata, açık tema](docs/screenshots/v2.1.0/bulk-update-progress-failure-light.png)
![Toplu güncelleme — kısmi hata, koyu tema](docs/screenshots/v2.1.0/bulk-update-progress-failure-dark.png)

### Önceki 2.0.0 sürümünden

- **Çok Sekmeli Ayarlar & Kaynak Bazlı Güncelleme Politikası:** Yerel paket yöneticisi (APT/DNF/Pacman/Zypper), Flatpak ve Snap için ayrı denetim zamanlaması (*Hiçbir zaman, Açılışta, Saatte bir, Günde bir, Haftada bir*), anlık otomatik kayıt ve sistemdeki `snapd` arka plan otomatik güncellemelerini duraklatma anahtarı.
- **Birleşik Disk ve Önbellek Temizliği:** APT indirme önbelleği, kullanılmayan `autoremove` paketleri, eski devre dışı Snap revizyonları ve artık Flatpak bileşenlerini tek tek seçip kazanılacak alanı görerek temizleme.
- **Başlangıç Uygulamaları (Autostart) Yönetimi:** Kullanıcı ve Sistem sekmeleriyle oturum açılışında çalışan uygulamaları açıp kapatma, düzenleme, test etme ve arayüzlü/arka plan/terminal modunda yeni ekleme.
- **Depo Taraması & Modern Arayüz:** Güncellemeler sekmesinde **Depoları Tara** ve son denetim saati, bağımsız pencerelerde tutarlı `HeaderBar` kontrolleri ve açık/koyu temayla uyumlu modern sekmeler.

- **Uygulama izinleri:** Yüklü sayfasındaki simgeli, sekmeli izin ekranından Flatpak izinleri ve özel klasör erişimi eklenip kaldırılabilir; Snap bağlantıları açılıp kapatılabilir. Yerel paketlerde mevcut güvenlik bilgileri gösterilir.
- **Tutarlı anahtar durumu:** Değişiklik ancak işlem başarılı olunca görünür. Parola penceresi iptal edilirse veya komut başarısız olursa önceki durum korunur. Başarılı Snap yetkilendirmesi 15 dakikaya kadar yeniden kullanılır.
- **Temayla uyumlu görünüm:** İzin ekranı yazıları uygulama ölçeğini izler; pencere kontrolleri diğer başlık düğmeleriyle daha uyumludur.
- **1.4.11 paket iyileştirmeleri:** Pacman paket keşfi ve seçili güncellemeler, APT çoklu mimari denetimi, Linux Mint APT yolu ve KDE Plasma, Cinnamon ve MATE pencere kontrolleri iyileştirildi.
- **1.4.10 özellikleri:** Sayfa yenilemeden liste uzlaştırma, uygulama kaynağını değiştirme, ayrı Sistem filtresi, eşzamanlı sağlayıcı işlemleri ve anlaşılır ilerleme görünümü korunur. Ayrıntılar [değişiklik kaydında](CHANGELOG.md).

Güncel kaynakları [build.sh](build.sh) ile paketleyip kurabilirsiniz. Betik sağlama özetini doğrular ve APT ile kurulum veya yeniden kurulum yapar; yönetici yetkisi yalnızca kurulum aşamasında istenir.

```bash
./build.sh
```

## Ekran Görüntüleri

<div align="center">

### Yazılım Keşfi ve Mağaza (Açık Tema)
![Mağaza ve Keşfet Görünümü](docs/screenshots/v2.0.0/discover-light.png)

### Yüklü Uygulamalar (Koyu Tema)
![Yüklü Uygulamalar Görünümü](docs/screenshots/v2.0.0/installed-dark.png)

### Uygulama İzinleri (Koyu Tema)
![Uygulama İzinleri](docs/screenshots/v2.0.0/permissions-dark.png)

### Disk ve Önbellek Temizliği (Koyu Tema)
![Disk ve Önbellek Temizliği](docs/screenshots/v2.0.0/cleanup-dark.png)

### Başlangıç Uygulamaları (Açık Tema)
![Başlangıç Uygulamaları](docs/screenshots/v2.0.0/autostart-light.png)

### Birleşik Güncelleme Merkezi (Koyu Tema)
![Güncellemeler Görünümü](docs/screenshots/v2.0.0/updates-dark.png)

### Uygulama kaynağını değiştirme

![Uygulama kaynağını değiştirme](docs/screenshots/v1.4.10/source-switch-dark-tr.png)

### Paylaşılan sistem bileşenleri

![Paylaşılan sistem bileşenleri](docs/screenshots/v1.4.10/system-dark-tr.png)

Görüntüler SourceDock 1.4.10’dan, sistem meta verileri yalnızca okunarak alındı; çekim sırasında paket işlemi çalıştırılmadı.

<br/>

**Diğer Ekranlar:**
[Uygulama Ayrıntıları](docs/screenshots/v1.4.10/details-light-tr-100-1366x768.png) &bull;
[Müstakil Paket Kurucu](docs/screenshots/v1.4.10/installer-dark-tr-100-1366x768.png) &bull;
[Ayarlar ve Güncelleme Politikası](docs/screenshots/v2.0.0/settings-update-policy-dark.png) &bull;
[Yardım Rehberi](docs/screenshots/v2.0.0/help-light.png) &bull;
[İşlem Günlüğü](docs/screenshots/v2.0.0/operations-dark.png) &bull;
[Paketler Görünümü](docs/screenshots/v2.0.0/packages-dark.png)

</div>

---

## Temel Özellikler

- **Birleşik Uygulama Yönetimi**: Duyarlı kenar çubuğu gezintisiyle sistem paketleri ve masaüstü uygulamaları arasında arama yapma, ayrıntıları inceleme ve kaldırma.
- **Açık çalışma alanları**: Keşfet, Yüklü, Güncellemeler, İşlemler, Sistem Paketleri, Paket Kur, Ayarlar ve Yardım bölümleri; Güncellemeler görünümünde Uygulamalar, Sistem, Runtime ve Firmware grupları.
- **Sağlayıcı odaklı mimari**: Birincil yerel entegrasyon APT'tir; DNF, Pacman ve Zypper arka uçları deneyseldir. Flatpak, Snap, AppImage, taşınabilir arşivler ve fwupd sistem araçlarına bağlı isteğe bağlı sağlayıcılardır.
- **Müstakil Paket Kurucu**: Yerel `.deb` paketlerini kurmadan önce açıklama, mimari, dosya boyutu, bağımlılıklar ve kaynak açısından önizleme imkânı.
- **Uygulama İzinleri**: Flatpak, Snap ve yerel paketlerin güvenlik bilgilerini inceleme; Flatpak klasör erişimi ve mevcut Snap bağlantılarını yönetme.
- **Güvenli İşlem Yürütme**: Dosya kilitleri (`flock`), zaman aşımı sınırları ve parola/kullanıcı yolu redaksiyonu ile donatılmış asenkron komut çalıştırıcısı.
- **Şeffaf İşlem Geçmişi**: Kullanıcı denetiminde dışa aktarılabilen ve temizlenebilen kayıt defteri.
- **Uygulama kaynağını değiştirme**: Mağaza, uygulamanın hangi kaynaktan kurulu olduğunu gösterir. “Ayrıca kur” mevcut kopyayı tutar; “Kaynağı değiştir” yeni paketi kurup doğruladıktan sonra seçilen eski paketi veri temizleme (purge) kullanmadan kaldırır. APT, Flatpak, Snap ve kullanılabilir diğer yerel kaynaklar arasında geçiş yapılabilir; ayarlar ve oturumlar otomatik taşınmaz.
- **Masaüstü Kişiselleştirme**: Sistem, Açık ve Koyu tema seçenekleri; %90–%125 arayüz ölçekleme desteği ve altı dilde yerelleştirme (TR/EN/DE/ES/PT-BR/FR).

---

## Kurulum

SourceDock, Debian tabanlı dağıtımlar (Zorin OS, Ubuntu, Debian, Linux Mint vb.) için standart Debian paketi (`.deb`) olarak dağıtılmaktadır.

1. Eşleşen `.deb` paketini ve SHA-256 sağlama özetini [SourceDock 2.1.0 sürümü](https://github.com/aliafacan/SourceDock/releases/tag/v2.1.0) sayfasından indirin.
2. Sağlama özetini doğrulayın:
   ```bash
   sha256sum -c sourcedock_2.1.0_all.deb.sha256
   ```
3. Paketi APT ile kurun:
   ```bash
   sudo apt install ./sourcedock_2.1.0_all.deb
   ```
4. Uygulamayı başlatın:
   ```bash
   sourcedock
   ```

*(Not: `voltapp` komutu geriye dönük uyumluluk için alias olarak korunmaktadır.)*

### Kaldırma

SourceDock’u ayarları koruyarak kaldırmak için:
```bash
sudo apt remove sourcedock
```

SourceDock’u sistem yapılandırması ve yerel cache ile birlikte tamamen kaldırmak için:
```bash
sudo apt purge sourcedock
rm -rf ~/.cache/sourcedock ~/.config/sourcedock
sudo apt autoremove
```

Eski `voltapp` paketi kuruluysa ayrıca kaldırın:
```bash
sudo apt purge voltapp
```

### GNOME Shell Masaüstü Entegrasyonu (İsteğe Bağlı)

`.deb` paketi, GNOME masaüstü sağ tık menü entegrasyonunu (`sourcedock-menu@aliafacan.dev`) `/usr/share/gnome-shell/extensions/` dizinine yükler. GNOME Shell, yeni eklentilerin masaüstü oturumunda kullanıcı tarafından açıkça etkinleştirilmesini gerektirir:

1. Eklentiyi etkinleştirin:
   ```bash
   gnome-extensions enable sourcedock-menu@aliafacan.dev
   ```
2. Durumunu doğrulayın:
   ```bash
   gnome-extensions info sourcedock-menu@aliafacan.dev
   ```

*(Not: Kurulum sonrasında eklenti GNOME Shell tarafından hemen tanınmazsa, oturumu kapatıp yeniden açarak masaüstü oturumunuzu yenileyin).*

---

## Uyumluluk ve Destek Matrisi

| Ortam | Durum | Doğrulama Kanıtı |
| :--- | :---: | :--- |
| **Zorin OS 18.1** | **Doğrulandı** | Gerçek kullanıcı ortamı testi: Temiz `.deb` kurulumu, canlı masaüstü kullanımı ve gerçek APT paketi kurma/kaldırma döngüsü. |
| **Zorin OS 17.x** | **Test Edilmedi** | Çekirdek yığın Ubuntu 22.04 ile uyumludur; otomatik CI test takımı kapsamındadır. |
| **Ubuntu 22.04 & 24.04** | **CI hedefi** | Depo CI iş akışı Xvfb/Openbox altında korumalı unittest takımını, Ruff, compileall ve `.deb` derleme kontrollerini çalıştırır. Güncel uzak CI sonucu burada iddia edilmemektedir. |
| **Debian 12** | **Uyumlu** | `.deb` paketi üzerinden bağımlılıklar uyumludur (Python 3.11+ ve GTK 3); canlı donanım testi beklemededir. |
| **Debian 11** | **Desteklenmiyor** | Varsayılan olarak Python 3.9 ile gelir; SourceDock kesin olarak Python >= 3.10 gerektirir. |
| **Fedora / openSUSE / Arch** | **Deneysel** | DNF, Zypper ve Pacman entegrasyonları mevcut ancak gerçek sistem doğrulaması beklemektedir; yerel paketleme (.rpm / PKGBUILD) sunulmamaktadır. |

Ayrıntılı ortam testleri ve mimari sınırlar için [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) belgesine bakınız.

---

## Sınırlar ve Güvenlik

- **Root Olarak Çalıştırmayın**: SourceDock daima normal kullanıcı oturumundan açılmalıdır. Yetki gerektiren paket işlemlerinde (APT/sistem eylemleri) bellek içi önbelleğe ve 15 dakikalık TTL sınırına sahip `sudo` üzerinden güvenli yetkilendirme istenir.
- **İsteğe Bağlı Araçlar**: Flatpak, Snap ve fwupd entegrasyonları tamamen isteğe bağlıdır; sistemde bulunmadıklarında hata vermeksizin devre dışı kalırlar.
- **Donanım Yazılımı**: Firmware cihazları salt okunur olarak incelenir; otomatik donanım yazımı asla başlatılmaz.
- **GNOME Shell Eklentisi**: İsteğe bağlı sağ tık menü eklentisi (`sourcedock-menu@aliafacan.dev`) modern GNOME Shell (46+) AppMenu API'lerini hedefler.

---

## Geliştiriciler İçin

### Gereksinimler
- Python 3.10+
- PyGObject & GTK 3: `python3-gi`, `python3-gi-cairo`, `gir1.2-gtk-3.0`, `gir1.2-gdkpixbuf-2.0`
- Test ve Paketleme: `xvfb`, `openbox`, `dpkg-dev`, `desktop-file-utils`

### Kaynak Koddan Çalıştırma
```bash
# Depo kökünden uygulamayı çalıştırma
python3 main.py

# Yerel bir .deb paketini müstakil kurucu modunda inceleme
python3 main.py /dosya/yolu/paket.deb
```

### Test Takımını Çalıştırma
Korumalı unittest takımı, Xvfb ekranı ve Openbox pencere yöneticisi altında çalıştırılır. Güncel test sayısı depo içindeki test keşfinden alınmalıdır:
```bash
xvfb-run -a bash -c 'openbox >/dev/null 2>&1 & wm=$!; trap "kill $wm 2>/dev/null || true" EXIT; /usr/bin/python3 tools/run_tests.py --require-wm'
```

### Debian Paketini Derleme
```bash
bash packaging/build_deb.sh dist
```

Güncel kaynakları paketleyip hemen kurmak veya aynı sürümü yeniden kurmak için:

```bash
./build.sh
```

Betik paketi ve SHA-256 dosyasını `dist/` dizinine kaydeder, doğrular ve APT ile
kurar. Yönetici yetkisi yalnızca kurulum aşamasında istenir. Paket oluşturma veya
doğrulama başarısız olursa kurulum başlamaz.

---

## Proje Dokümantasyonu

- [Katkı Rehberi](CONTRIBUTING.md)
- [Topluluk Kuralları](CODE_OF_CONDUCT.md)
- [Mimari Yapı](docs/ARCHITECTURE.md)
- [Uyumluluk Tablosu](docs/COMPATIBILITY.md)
- [Değişiklik Günlüğü](CHANGELOG.md)
- [Güvenlik Politikası](SECURITY.md)
- [Lisans (GPL-3.0)](LICENSE)
