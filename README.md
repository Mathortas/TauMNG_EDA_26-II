# TauMNG_EDA_26-II

USearch v2.26.4 !!!!!!!!!

## carpetas

* `HNSWOriginal/`: USearch sin cambios
* `SemiTau/`: tau = 0.1 * d1
* `AutoTau/`: margen = desviacion estandar
* `ann-benchmarks/`: archivos para conectar los grafos al annbenchmarks en `ann_benchmarks/algorithms/` (`hnsw_original`, `semi_tau`, `auto_tau`)

Rama `Modificados`: solo los archivos modificados.!!!!!!

## script del informe

k = 50 y 5 runs, con sift y fashion, para cada version 

```bat
python run.py --local --dataset sift-128-euclidean --algorithm NOMBREALGORITMO --count 50 --runs 5
python run.py --local --dataset fashion-mnist-784-euclidean --algorithm NOMBREALGORITMO --count 50 --runs 5
```

Nombres

hnsw-original

semi-tau

auto-tau

## para compilar y probar

Todo desde la x64 Native Tools Command Prompt.

Entorno:

```bat
python -m venv venv
venv\Scripts\activate.bat
pip install -r ann-benchmarks\requirements.txt
pip install pybind11 setuptools numpy
```

al compilar es una version a la vez, pq las 3 se instalan como usearch.

HNSWOriginal:

```bat
cd HNSWOriginal
rmdir /s /q build usearch.egg-info
pip install . --no-build-isolation --no-deps --force-reinstall
cd ..\ann-benchmarks
python run.py --local --dataset fashion-mnist-784-euclidean --algorithm hnsw-original --count 50 --runs 1
cd ..
```

SemiTau:

```bat
cd SemiTau
rmdir /s /q build usearch.egg-info
pip install . --no-build-isolation --no-deps --force-reinstall
cd ..\ann-benchmarks
python run.py --local --dataset fashion-mnist-784-euclidean --algorithm semi-tau --count 50 --runs 1
cd ..
```

AutoTau:

```bat
cd AutoTau
rmdir /s /q build usearch.egg-info
pip install . --no-build-isolation --no-deps --force-reinstall
cd ..\ann-benchmarks
python run.py --local --dataset fashion-mnist-784-euclidean --algorithm auto-tau --count 50 --runs 1
cd ..
```
--dataset sift-128-euclidean para compilar el sift en vez de fashion
## resultados

```bat
cd ann-benchmarks
python plot.py --dataset sift-128-euclidean --count 50 -X logit -o sift_recall_qps.png
python plot.py --dataset fashion-mnist-784-euclidean --count 50 -X logit -o fashion_recall_qps.png
python data_export.py --output resultados.csv
```
