# Windows GTK taşıması

Bu dizin, Linux kaynaklarını değiştirmeden mevcut GTK uygulamasını MSYS2
UCRT64 üzerinde çalıştırır. Windows adapter sınırı yalnızca Python arama yolu
ve mevcut `main.py` girişinin çağrılmasıdır; backend/UI davranışı yeniden
uygulanmaz.

PowerShell:

```powershell
.\win\gtk\install-msys2-ucrt64.ps1
.\win\gtk\run.ps1
```

MSYS2 shell içinden doğrudan:

```bash
bash win/gtk/run-ucrt64.sh
```

