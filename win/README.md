# Windows winget backend

`win/backend/winget.py` mevcut `BaseNativeProvider` ve model sözleşmelerini
kullanır. `WingetProvider`, enjekte edilen runner üzerinden winget mevcutluk
kontrolü, arama, kurulu paketler, güncelleme listesi ve install/update/remove/
update-all işlemlerini sağlar. Çıktı UTF-8 olarak (hatalı byte'lar replacement
ile) ayrıştırılır; tablo başlıkları ve kolonları kullanılır.

Winget yoksa `is_available()` `False` döner. Operasyon çağrıları App Installer
kurulumu için anlaşılır `BackendError` üretir. Testler sahte runner kullanır;
winget kurulumu gerektirmez:

```powershell
python -m unittest discover -s win/tests -p "test_*.py"
```
