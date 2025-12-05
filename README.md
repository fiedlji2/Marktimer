# Marktimer AprilTag demo

Jednoduchá Python aplikace, která snímá obraz z webkamery a v reálném čase detekuje značky typu `DICT_APRILTAG_16h5`. Detekované značky zvýrazní, do obrazu zapíše jejich ID a souřadnice středu a současně souřadnice vypíše do konzole. V jednom snímku může být více tagů i se stejným ID.

## Požadavky
- Python 3.10+
- OpenCV s podporou ArUco/AprilTag, např. balíček `opencv-contrib-python`

```bash
pip install opencv-contrib-python
```

## Spuštění
```bash
python main.py
```

Během běhu je v okně webkamerového náhledu možné detekovat více tagů. Program ukončíte stisknutím klávesy `q` v okně aplikace.
