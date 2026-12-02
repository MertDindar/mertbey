r"""
Tarih Arenası: TripoSR toplu model üretimi.

Ne yapar: refs klasöründeki her görselden (ör. ataturk.jpg) dokulu bir GLB modeli üretir
ve sonuçları tarih_arenasi_out\<kahraman>.glb olarak tek klasörde toplar.

Nasıl çalıştırılır (TripoSR'ın kendi Python ortamında):
    cd C:\\Users\\Quantum\\Documents\\NEXORA\\model_source\\triposr
    python triposr_toplu.py

Görseller: refs klasörüne kahraman adıyla koy (ataturk.jpg, einstein.jpg, tesla.jpg,
curie.jpg, fatih.jpg, sinan.jpg, piri.jpg, cahit.jpg ...). En iyi sonuç için: kişi önden
baksın, yüz net görünsün, tek kişi olsun. Arka planı TripoSR kendisi temizler.
"""
import pathlib
import shutil
import subprocess
import sys

TRIPO = pathlib.Path(__file__).resolve().parent
REFS = TRIPO / "refs"
WORK = TRIPO / "tarih_arenasi_tmp"
OUT = TRIPO / "tarih_arenasi_out"
EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main():
    if not (TRIPO / "run.py").exists():
        sys.exit("run.py bulunamadı. Bu dosyayı TripoSR klasörünün içine koy ve orada çalıştır.")
    if not REFS.exists():
        REFS.mkdir()
        sys.exit(f"{REFS} klasörü oluşturuldu. Görselleri içine koyup tekrar çalıştır.")
    images = sorted(p for p in REFS.iterdir() if p.suffix.lower() in EXTS)
    if not images:
        sys.exit(f"{REFS} içinde görsel yok.")
    OUT.mkdir(exist_ok=True)
    for img in images:
        hero = img.stem.lower()
        tmp = WORK / hero
        cmd = [
            sys.executable, str(TRIPO / "run.py"), str(img),
            "--output-dir", str(tmp),
            "--model-save-format", "glb",
            "--bake-texture", "--texture-resolution", "1024",
            "--foreground-ratio", "0.85",
            "--mc-resolution", "256",
        ]
        print(f"\n=== {hero} ===\n" + " ".join(cmd), flush=True)
        r = subprocess.run(cmd, cwd=TRIPO)
        produced = list(tmp.rglob("mesh.glb"))
        if r.returncode != 0 or not produced:
            print(f"!! {hero} için model üretilemedi (çıkış kodu {r.returncode}).")
            continue
        target = OUT / f"{hero}.glb"
        shutil.copyfile(produced[0], target)
        print(f"Tamam: {target}")
    print(f"\nBitti. Modeller burada: {OUT}\nBu klasördeki .glb dosyalarını Claude'a yükle.")


if __name__ == "__main__":
    main()
