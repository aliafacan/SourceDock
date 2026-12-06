# Windows port iskeleti

GTK bağımlılığına dokunmadan çalışan giriş noktasıdır:

```powershell
python -m win.app.main
```

Gerçek sağlayıcıyı `run(backend=...)` veya `WindowsAppWindow(backend=...)` ile
enjekte edin. Backend; `discover`, `installed`, `updates`, `packages` ve
`operations` metotlarını sağlamalıdır. Varsayılan backend güvenli boş durumdur.
