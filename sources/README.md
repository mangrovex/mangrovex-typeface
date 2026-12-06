# Fuentes originales requeridas

La construcción usa los 18 TTF originales de Montserrat Alternates: nueve pesos rectos y sus nueve cursivas. Desde la raíz del repositorio, copia los archivos de la revisión exacta del proyecto original:

```sh
montserrat_tmp=$(mktemp -d)
git clone https://github.com/JulietaUla/Montserrat.git "$montserrat_tmp"
git -C "$montserrat_tmp" checkout --detach 555facfb2a18c72c3c0380f0d9c0f060453a9058
cp "$montserrat_tmp"/fonts-alternates/ttf/MontserratAlternates-*.ttf sources/
```

Los TTF originales se mantienen como entradas locales. La procedencia está registrada en `PROVENANCE.md` y los hashes en `SHA256SUMS`. La construcción verifica esos hashes antes de producir derivados.
